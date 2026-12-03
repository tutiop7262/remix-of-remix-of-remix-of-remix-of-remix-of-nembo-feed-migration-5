export const GGS_STORY_CREAMBATH = {
  service: 'Creambath',
  startingPrice: 80000,
  currency: 'IDR',
  priceKind: 'starting',
} as const;

export function formatCreambathPrice(price: number) {
  return `Rp${new Intl.NumberFormat('id-ID').format(price)}`;
}