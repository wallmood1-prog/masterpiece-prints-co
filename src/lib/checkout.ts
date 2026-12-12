// Checkout Shopify.
// Configurazione (variabili d'ambiente del progetto Lovable):
//   VITE_SHOPIFY_STORE_DOMAIN       es. nome-negozio.myshopify.com  (obbligatoria;
//                                   in alternativa viene letta VITE_SHOPIFY_STORE)
//   VITE_SHOPIFY_STOREFRONT_TOKEN   token PUBBLICO della Storefront API (facoltativo).
// Con il token si crea il carrello via Storefront API; senza, si usa il "cart permalink"
// di Shopify, che richiede solo il dominio. Non usare MAI qui un token Admin.
import type { CartItem } from "./cart";
import { products } from "./products";

const env = import.meta.env as Record<string, string | undefined>;

function normalizeDomain(value?: string): string {
  return (value ?? "")
    .trim()
    .replace(/^https?:\/\//, "")
    .replace(/\/.*$/, "");
}

const DOMAIN = normalizeDomain(env.VITE_SHOPIFY_STORE_DOMAIN || env.VITE_SHOPIFY_STORE);
const STOREFRONT_TOKEN = (env.VITE_SHOPIFY_STOREFRONT_TOKEN ?? "").trim();
const API_VERSION = "2026-07";

export const isCheckoutConfigured = DOMAIN.length > 0;

const LEGACY_SIZES = ["Small", "Medium", "Large"];

/** ID della variante Shopify di una riga del carrello (anche per carrelli salvati prima della correzione). */
export function resolveVariantId(item: CartItem): string | undefined {
  if (item.variantId) return item.variantId;
  const product = products.find((p) => p.slug === item.slug);
  if (!product?.variants?.length) return undefined;
  const exact = product.variants.find((v) => v.title === item.size);
  if (exact) return exact.id;
  const legacyIdx = LEGACY_SIZES.indexOf(item.size);
  return legacyIdx >= 0 ? product.variants[legacyIdx]?.id : undefined;
}

type Line = { id: string; qty: number };

function toLines(items: CartItem[]): Line[] {
  const missing: string[] = [];
  const lines: Line[] = [];
  for (const item of items) {
    const id = resolveVariantId(item);
    if (id) lines.push({ id, qty: item.qty });
    else missing.push(item.title);
  }
  if (missing.length) {
    throw new Error(
      `Misura non disponibile per: ${missing.join(", ")}. Rimuovila e aggiungila di nuovo.`,
    );
  }
  return lines;
}

function permalink(lines: Line[], discountCode?: string): string {
  const path = lines.map((l) => `${l.id}:${l.qty}`).join(",");
  const url = new URL(`https://${DOMAIN}/cart/${path}`);
  if (discountCode) url.searchParams.set("discount", discountCode);
  return url.toString();
}

async function storefrontCart(lines: Line[], discountCode?: string): Promise<string> {
  const res = await fetch(`https://${DOMAIN}/api/${API_VERSION}/graphql.json`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-Shopify-Storefront-Access-Token": STOREFRONT_TOKEN,
    },
    body: JSON.stringify({
      query: `mutation CartCreate($input: CartInput!) {
        cartCreate(input: $input) { cart { checkoutUrl } userErrors { message } }
      }`,
      variables: {
        input: {
          lines: lines.map((l) => ({
            merchandiseId: `gid://shopify/ProductVariant/${l.id}`,
            quantity: l.qty,
          })),
          ...(discountCode ? { discountCodes: [discountCode] } : {}),
        },
      },
    }),
  });
  if (!res.ok) throw new Error(`Storefront API ${res.status}`);
  const json = await res.json();
  const payload = json?.data?.cartCreate;
  const errors: { message: string }[] = payload?.userErrors ?? [];
  if (errors.length) throw new Error(errors.map((e) => e.message).join("; "));
  const url: string | undefined = payload?.cart?.checkoutUrl;
  if (!url) throw new Error("checkoutUrl mancante");
  return url;
}

/** Restituisce l'URL del checkout Shopify per gli articoli del carrello. */
export async function createCheckoutUrl(items: CartItem[], discountCode?: string): Promise<string> {
  if (!isCheckoutConfigured) throw new Error("Checkout non configurato: manca il dominio Shopify.");
  if (!items.length) throw new Error("Il carrello è vuoto.");
  const lines = toLines(items);
  const code = discountCode?.trim().toUpperCase() || undefined;
  if (STOREFRONT_TOKEN) {
    try {
      return await storefrontCart(lines, code);
    } catch (err) {
      console.error("[checkout] Storefront API non riuscita, uso il cart permalink", err);
    }
  }
  return permalink(lines, code);
}
