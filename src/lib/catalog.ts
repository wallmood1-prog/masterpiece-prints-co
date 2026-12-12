// Helpers del catalogo.
// `products.ts` viene rigenerato per intero dallo script "Auto-update products":
// tutto ciò che non è il dato grezzo vive qui, così non viene sovrascritto.
import { products, SIZES, type Product } from "./products";

export { products, formatPrice, STYLES, COLORS, SIZES, type Product } from "./products";

const CATEGORY_NAMES: Record<string, string> = {
  Impressionism: "Impressionismo",
  "Post-Impressionism": "Post-Impressionismo",
  "Renaissance Art": "Rinascimento",
  "Baroque Art": "Barocco",
  Romanticism: "Romanticismo",
  Realism: "Realismo",
  "Japanese Art Print": "Stampe giapponesi",
};

export const categories = Object.entries(CATEGORY_NAMES)
  .filter(([key]) => products.some((p) => p.style === key || p.category === key))
  .map(([key, name]) => ({ key, name }));

export const artists = [...new Set(products.map((p) => p.artist).filter(Boolean))].sort((a, b) =>
  a.localeCompare(b, "it"),
);

export function getProduct(slug: string): Product | undefined {
  return products.find((p) => p.slug === slug);
}

export function relatedProducts(product: Product, limit = 4): Product[] {
  const others = products.filter((p) => p.slug !== product.slug);
  const sameArtist = product.artist ? others.filter((p) => p.artist === product.artist) : [];
  const sameStyle = others.filter((p) => p.style === product.style && !sameArtist.includes(p));
  return [...sameArtist, ...sameStyle].slice(0, limit);
}

/** URL dell'immagine dell'opera (il campo `file` generato è vuoto: si usa `imageUrl`). */
export function productImage(p: { imageUrl?: string; file?: string }): string {
  return p.imageUrl || p.file || "";
}

/** Ridimensiona le immagini del CDN Shopify alla larghezza richiesta (meno peso, LCP migliore). */
export function artworkImage(url: string, width = 800): string {
  if (!url) return "";
  if (!url.includes("cdn.shopify.com")) return url;
  try {
    const u = new URL(url);
    u.searchParams.set("width", String(width));
    return u.toString();
  } catch {
    return url;
  }
}

export type SizeOption = { label: string; price: number; variantId?: string };

/** Misure acquistabili: le varianti reali Shopify, con i loro prezzi reali. */
export function sizeOptions(product: Product): SizeOption[] {
  if (product.variants?.length) {
    return product.variants.map((v) => ({
      label: v.title,
      price: Number.parseFloat(v.price),
      variantId: v.id,
    }));
  }
  return SIZES.map((s) => ({ label: s.label, price: Math.round(product.price * s.factor) }));
}
