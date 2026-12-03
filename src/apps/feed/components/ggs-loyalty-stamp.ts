import { GGS_LOGO_EMBLEM_PATH } from './ggs-logo-stamp-path';
import womenLogo from '@/assets/ggs-beauty-logo-card.png?inline';
import menLogo from '@/assets/ggs-men-logo-white.png?inline';
import womenSilhouette from '@/assets/ggs-card-silhouette-women.png?inline';
import menSilhouette from '@/assets/ggs-card-silhouette-men.png?inline';

/** Greyscale hair-silhouette masks tinted per side as the card's background art. */
const CARD_SILHOUETTES = { women: womenSilhouette, men: menSilhouette } as const;

/** Background hair silhouette: a tinted rect seen through the silhouette mask, clipped to the paper. */
const silhouetteArt = (id: string, audience: StampCardAudience, x: number, y: number, size: number, fill: string, opacity: number) =>
  `<defs><mask id="${id}" maskUnits="userSpaceOnUse" x="0" y="0" width="${STAMP_CARD.widthMm}" height="${STAMP_CARD.heightMm}"><image href="${CARD_SILHOUETTES[audience]}" x="${x}" y="${y}" width="${size}" height="${size}"/></mask></defs>
  <rect width="${STAMP_CARD.widthMm}" height="${STAMP_CARD.heightMm}" fill="${fill}" fill-opacity="${opacity}" mask="url(#${id})"><title>Siluet rambut</title></rect>`;

/**
 * Contact icons for the card front, each drawn upright and symmetric on a 24-unit grid whose
 * centre (12, 12) lands exactly on the centre of its white disc.
 */
export const CONTACT_ICON_SCALE = 0.14;
export const CONTACT_ICONS = {
  phone: '<rect x="6" y="2" width="12" height="20" rx="2.5"/><line x1="10.5" y1="18" x2="13.5" y2="18"/>',
  instagram: '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="16.8" cy="7.2" r="0.5"/>',
  pin: '<path d="M12 22C12 22 4.5 15.6 4.5 9.5a7.5 7.5 0 0 1 15 0C19.5 15.6 12 22 12 22Z"/><circle cx="12" cy="9.5" r="2.6"/>',
} as const;

/** Each audience's own logo on the card front: placement in mm, keeping the artwork's proportions. */
const CARD_LOGOS = {
  women: { href: womenLogo, x: 7.5, y: 10.5, width: 34, height: 34 },
  men: { href: menLogo, x: 11, y: 9, width: 27, height: 37 },
} as const;

export type StampInkId = 'magenta' | 'navy' | 'black';

export type StampInkPreset = {
  id: StampInkId;
  label: string;
  hex: string;
  note: string;
};

export const GGS_LOYALTY_STAMP = {
  brand: 'GGS BEAUTY & GROOMING',
  subtitle: 'KARTU LANGGANAN • 10× KUNJUNGAN',
  innerHeading: '10 STEMPEL',
  diameterCm: 4.5,
  diameterMm: 45,
  stampCount: 10,
  exportDpi: 600,
  exportPx: Math.round((45 / 25.4) * 600),
  rewardLead: 'DATANG 10× GRATIS:',
  femaleReward: 'CEWEK • GRATIS CREAMBATH',
  maleReward: 'COWOK • GRATIS CUKUR',
} as const;

export const STAMP_INK_PRESETS: readonly StampInkPreset[] = [
  { id: 'magenta', label: 'Magenta GGS', hex: '#b81559', note: 'Warna khas GGS' },
  { id: 'navy', label: 'Biru Navy', hex: '#0f2942', note: 'Netral cewek & cowok' },
  { id: 'black', label: 'Hitam Master', hex: '#111111', note: 'Siap cetak tukang stempel' },
] as const;

export const STAMP_SLOTS = Array.from({ length: GGS_LOYALTY_STAMP.stampCount }, (_, i) => {
  const num = i + 1;
  const row = i < 5 ? 0 : 1;
  const col = i % 5;
  return {
    number: num,
    cx: 129 + col * 48,
    cy: row === 0 ? 168 : 218,
    isReward: num === GGS_LOYALTY_STAMP.stampCount,
  };
});

/* ============ Business-card sized loyalty card, printed on both sides ============ */

export type StampCardAudience = 'women' | 'men';
export type StampCardSide = 'front' | 'back';

const GGS_CARD_ADDRESS = 'Jl. Cimanuk No. 309, Sukagalih, Garut';

export const GGS_BEAUTY_CARD = {
  brand: 'GGS Beauty',
  subtitle: 'KARTU LANGGANAN • KHUSUS CEWEK',
  visitsRequired: 10,
  reward: 'GRATIS CREAMBATH',
  whatsapp: '0823-4277-7723',
  instagram: '@ggsbeauty.hair.co',
  address: GGS_CARD_ADDRESS,
} as const;

export const GGS_MEN_CARD = {
  brand: 'GGS Barber',
  subtitle: 'KARTU LANGGANAN • KHUSUS COWOK',
  visitsRequired: 10,
  reward: 'GRATIS CUKUR',
  whatsapp: '0813-3335-9200',
  instagram: '@hairstudio.ggs.grt',
  address: GGS_CARD_ADDRESS,
} as const;

export const STAMP_CARDS = { women: GGS_BEAUTY_CARD, men: GGS_MEN_CARD } as const;

/** Standard Indonesian business card, 9 × 5.5 cm. Front = name card, back = ten stamp circles. */
export const STAMP_CARD = {
  widthMm: 90,
  heightMm: 55,
  count: 10,
  columns: 5,
  circleMm: 13,
  gapMm: 3.5,
  rowPitchMm: 18.5,
  firstRowCenterMm: 23,
  bandMm: 9,
  exportDpi: 600,
} as const;

export const STAMP_CARD_EXPORT_PX = {
  width: Math.round((STAMP_CARD.widthMm / 25.4) * STAMP_CARD.exportDpi),
  height: Math.round((STAMP_CARD.heightMm / 25.4) * STAMP_CARD.exportDpi),
} as const;

const CARD_SIDE_MARGIN_MM =
  (STAMP_CARD.widthMm -
    STAMP_CARD.columns * STAMP_CARD.circleMm -
    (STAMP_CARD.columns - 1) * STAMP_CARD.gapMm) /
  2;

/** Centre of every stamp circle on the back, in mm from the top-left paper corner. */
export const STAMP_CARD_CELLS = Array.from({ length: STAMP_CARD.count }, (_, i) => ({
  number: i + 1,
  cx: CARD_SIDE_MARGIN_MM + STAMP_CARD.circleMm / 2 + (i % STAMP_CARD.columns) * (STAMP_CARD.circleMm + STAMP_CARD.gapMm),
  cy: STAMP_CARD.firstRowCenterMm + Math.floor(i / STAMP_CARD.columns) * STAMP_CARD.rowPitchMm,
  isReward: i + 1 === STAMP_CARD.count,
}));

/** Baseline of the number + POIN line, just above each circle and never inside or below it. */
export const stampCardLabelY = (cy: number) => cy - STAMP_CARD.circleMm / 2 - 1.1;

const escapeXml = (value: string) =>
  value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const SANS = `font-family="Arial, Helvetica, sans-serif"`;
const SERIF = `font-family="Georgia, 'Times New Roman', serif"`;

const dotCluster = (x: number, y: number, fill: string, opacity: number) =>
  [0, 1, 2]
    .flatMap((row) => [0, 1, 2].filter((col) => (row + col) % 2 === 0 || row === 1).map((col) =>
      `<circle cx="${x + col * 1.7}" cy="${y + row * 1.7}" r="0.42" fill="${fill}" fill-opacity="${opacity}"/>`))
    .join('');

function buildCardFront(inkHex: string, audience: StampCardAudience): string {
  const card = STAMP_CARDS[audience];
  const logo = CARD_LOGOS[audience];
  const { widthMm: w, heightMm: h } = STAMP_CARD;
  const contact = (y: number, icon: string, lines: readonly string[]) => `<g>
    <circle cx="54.5" cy="${y}" r="2.7" fill="#ffffff"/>
    <g transform="translate(54.5 ${y}) scale(${CONTACT_ICON_SCALE}) translate(-12 -12)" fill="none" stroke="${inkHex}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">${icon}</g>
    ${lines.map((line, i) => `<text x="59.2" y="${y + 0.95 - (lines.length - 1) * 1.6 + i * 3.2}" ${SANS} font-size="2.55" font-weight="700" fill="#ffffff">${escapeXml(line)}</text>`).join('')}
  </g>`;
  const [street = '', ...rest] = card.address.split(', ');

  return `<defs>
    <clipPath id="ggs-card-front-clip-${audience}"><rect width="${w}" height="${h}"/></clipPath>
    <radialGradient id="ggs-card-front-glow-${audience}" cx="0.28" cy="0.5" r="0.75">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.22"/>
    </radialGradient>
  </defs>
  <rect width="${w}" height="${h}" fill="${inkHex}"/>
  <rect width="${w}" height="${h}" fill="url(#ggs-card-front-glow-${audience})"/>
  ${silhouetteArt(`ggs-card-front-hair-${audience}`, audience, 37, audience === 'men' ? -1 : -4, 62, '#ffffff', 0.16)}
  <g clip-path="url(#ggs-card-front-clip-${audience})">
    <circle cx="${w}" cy="0" r="12.5" fill="#ffffff" fill-opacity="0.2"/>
    <circle cx="${w}" cy="0" r="15.5" fill="none" stroke="#ffffff" stroke-width="0.25" stroke-opacity="0.7"/>
    <circle cx="0" cy="${h}" r="8" fill="#ffffff" fill-opacity="0.2"/>
    <circle cx="0" cy="${h}" r="10.5" fill="none" stroke="#ffffff" stroke-width="0.25" stroke-opacity="0.7"/>
  </g>
  ${dotCluster(4.5, 4.5, '#ffffff', 0.55)}
  ${dotCluster(w - 8.5, h - 8.5, '#ffffff', 0.55)}
  <image href="${logo.href}" x="${logo.x}" y="${logo.y}" width="${logo.width}" height="${logo.height}" preserveAspectRatio="xMidYMid meet"><title>Logo ${escapeXml(card.brand)}</title></image>
  <line x1="47.5" y1="11" x2="47.5" y2="44" stroke="#ffffff" stroke-width="0.25" stroke-opacity="0.7"/>
  ${contact(17.5, CONTACT_ICONS.phone, [card.whatsapp])}
  ${contact(27, CONTACT_ICONS.instagram, [card.instagram])}
  ${contact(36.5, CONTACT_ICONS.pin, [street, rest.join(', ')])}`;
}

function buildCardBack(inkHex: string, audience: StampCardAudience): string {
  const card = STAMP_CARDS[audience];
  const { widthMm: w, heightMm: h, bandMm, circleMm } = STAMP_CARD;
  const r = circleMm / 2;

  const cells = STAMP_CARD_CELLS.map(({ number, cx, cy, isReward }) => {
    const labelY = stampCardLabelY(cy);
    return `<g>
    <circle cx="${cx}" cy="${cy}" r="${r - 0.2}" fill="#ffffff" stroke="${inkHex}" stroke-width="0.4"/>${isReward ? `
    <circle cx="${cx}" cy="${cy}" r="${r - 1.3}" fill="none" stroke="${inkHex}" stroke-width="0.25" stroke-dasharray="0.5 0.7"/>` : ''}
    <rect x="${cx - 6.5}" y="${labelY - 1.85}" width="3" height="2.4" rx="1.2" fill="${inkHex}"/>
    <text x="${cx - 5}" y="${labelY}" text-anchor="middle" ${SANS} font-size="1.7" font-weight="700" fill="#ffffff">${number}</text>
    <text x="${cx - 3}" y="${labelY}" ${SANS} font-size="1.4" font-weight="700" fill="${inkHex}">POIN</text>
    <line x1="${cx + 1}" y1="${labelY + 0.2}" x2="${cx + 6.5}" y2="${labelY + 0.2}" stroke="${inkHex}" stroke-width="0.2"/>
  </g>`;
  }).join('\n  ');

  return `<rect width="${w}" height="${h}" fill="${inkHex}" fill-opacity="0.07"/>
  ${silhouetteArt(`ggs-card-back-hair-${audience}`, audience, 20, audience === 'men' ? 9.5 : 6.5, 50, inkHex, 0.2)}
  <rect width="${w}" height="${bandMm}" fill="${inkHex}"/>
  <text x="5" y="6.3" ${SERIF} font-size="4.6" font-style="${audience === 'men' ? 'normal' : 'italic'}" fill="#ffffff">${escapeXml(card.brand)}</text>
  <text x="${w - 5}" y="4" text-anchor="end" ${SANS} font-size="1.7" font-weight="700" letter-spacing="0.3" fill="#ffffff" fill-opacity="0.9">SETELAH ${card.visitsRequired}× KUNJUNGAN</text>
  <text x="${w - 5}" y="7.4" text-anchor="end" ${SANS} font-size="2.9" font-weight="700" fill="#ffffff">${escapeXml(card.reward)}</text>
  ${cells}`;
}

/**
 * Builds one side of the print-ready loyalty card at business-card size.
 * 1 SVG unit = 1 mm, so width/height carry the real 90 × 55 mm.
 */
export function buildStampCardSvg(inkHex: string, side: StampCardSide, audience: StampCardAudience = 'women'): string {
  const card = STAMP_CARDS[audience];
  const { widthMm, heightMm } = STAMP_CARD;
  const label = side === 'front'
    ? `Sisi depan kartu nama ${escapeXml(card.brand)}`
    : `Sisi belakang kartu ${escapeXml(card.brand)} berisi ${STAMP_CARD.count} bulatan stempel`;
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${widthMm}mm" height="${heightMm}mm" viewBox="0 0 ${widthMm} ${heightMm}" role="img" aria-label="${label}, ${widthMm} mm × ${heightMm} mm">
  <rect x="0" y="0" width="${widthMm}" height="${heightMm}" fill="#ffffff"/>
  ${side === 'front' ? buildCardFront(inkHex, audience) : buildCardBack(inkHex, audience)}
</svg>`;
}

/** Builds a print-ready 45 mm × 45 mm vector SVG (1 unit = 0.1 mm) for rubber/flash stamp production. */
export function buildLoyaltyStampSvg(inkHex: string): string {
  const slotsMarkup = STAMP_SLOTS.map(({ number, cx, cy, isReward }) => {
    if (isReward) {
      return [
        `<circle cx="${cx}" cy="${cy}" r="19" fill="${inkHex}" stroke="${inkHex}" stroke-width="2.4"/>`,
        `<circle cx="${cx}" cy="${cy}" r="15" fill="none" stroke="#ffffff" stroke-width="1.4" stroke-dasharray="2.4 2"/>`,
        `<text x="${cx}" y="${cy + 1}" text-anchor="middle" dominant-baseline="central" font-family="'DM Sans', Arial, sans-serif" font-size="14.5" font-weight="800" fill="#ffffff">${number}</text>`,
      ].join('');
    }
    return [
      `<circle cx="${cx}" cy="${cy}" r="19" fill="none" stroke="${inkHex}" stroke-width="2.4"/>`,
      `<text x="${cx}" y="${cy + 1}" text-anchor="middle" dominant-baseline="central" font-family="'DM Sans', Arial, sans-serif" font-size="14.5" font-weight="700" fill="${inkHex}">${number}</text>`,
    ].join('');
  }).join('');

  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="${GGS_LOYALTY_STAMP.diameterMm}mm" height="${GGS_LOYALTY_STAMP.diameterMm}mm" viewBox="0 0 450 450" role="img" aria-label="Desain stempel bulat 4,5 cm 10 kunjungan GGS Beauty &amp; Grooming">
  <defs>
    <path id="ggst-top-arc" d="M 47,225 A 178,178 0 1,1 403,225" />
    <path id="ggst-bottom-arc" d="M 38,225 A 187,187 0 0,0 412,225" />
  </defs>
  <circle cx="225" cy="225" r="219" fill="none" stroke="${inkHex}" stroke-width="6" />
  <circle cx="225" cy="225" r="208" fill="none" stroke="${inkHex}" stroke-width="2" />
  <circle cx="225" cy="225" r="158" fill="none" stroke="${inkHex}" stroke-width="2" />
  <circle cx="225" cy="225" r="152" fill="none" stroke="${inkHex}" stroke-width="1.2" stroke-dasharray="3 3.5" />

  <text font-family="'DM Sans', Arial, sans-serif" font-size="21.5" font-weight="800" letter-spacing="2.6" fill="${inkHex}">
    <textPath href="#ggst-top-arc" startOffset="50%" text-anchor="middle">★ ${escapeXml(GGS_LOYALTY_STAMP.brand)} ★</textPath>
  </text>
  <text font-family="'DM Sans', Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="1.6" fill="${inkHex}">
    <textPath href="#ggst-bottom-arc" startOffset="50%" text-anchor="middle">${escapeXml(GGS_LOYALTY_STAMP.subtitle)}</textPath>
  </text>

  <text x="225" y="122" text-anchor="middle" font-family="'DM Sans', Arial, sans-serif" font-size="19" font-weight="800" letter-spacing="2" fill="${inkHex}">${escapeXml(GGS_LOYALTY_STAMP.innerHeading)}</text>
  <line x1="154" y1="133" x2="296" y2="133" stroke="${inkHex}" stroke-width="1.6" />

  ${slotsMarkup}

  <line x1="112" y1="252" x2="338" y2="252" stroke="${inkHex}" stroke-width="1.8" />
  <text x="225" y="275" text-anchor="middle" font-family="'DM Sans', Arial, sans-serif" font-size="13.5" font-weight="800" letter-spacing="1.4" fill="${inkHex}">${escapeXml(GGS_LOYALTY_STAMP.rewardLead)}</text>
  <text x="225" y="301" text-anchor="middle" font-family="'DM Sans', Arial, sans-serif" font-size="14.5" font-weight="800" letter-spacing="0.4" fill="${inkHex}">${escapeXml(GGS_LOYALTY_STAMP.femaleReward)}</text>
  <text x="225" y="324" text-anchor="middle" font-family="'DM Sans', Arial, sans-serif" font-size="14.5" font-weight="800" letter-spacing="0.4" fill="${inkHex}">${escapeXml(GGS_LOYALTY_STAMP.maleReward)}</text>
  <text x="225" y="346" text-anchor="middle" font-family="'DM Sans', Arial, sans-serif" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="${inkHex}">★ TERIMA KASIH ★</text>
</svg>`;
}

/** Clean GGS Beauty brand stamp used to mark each Ø 45 mm card circle: Ø 40 mm, vector, 1 unit = 0.1 mm. */
export const GGS_CLEAN_STAMP = { diameterMm: 40, exportPx: Math.round((40 / 25.4) * 600) } as const;

export function buildCleanBrandStampSvg(inkHex: string): string {
  const font = `font-family="'DM Sans', Arial, sans-serif"`;
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="40mm" height="40mm" viewBox="0 0 400 400" role="img" aria-label="Stempel bersih GGS Beauty Ø 4 cm">
  <defs>
    <path id="ggsc-top" d="M 72,200 A 128,128 0 1,1 328,200" />
    <path id="ggsc-bottom" d="M 58,200 A 142,142 0 0,0 342,200" />
  </defs>
  <circle cx="200" cy="200" r="194" fill="none" stroke="${inkHex}" stroke-width="7" />
  <circle cx="200" cy="200" r="182" fill="none" stroke="${inkHex}" stroke-width="2" />
  <circle cx="200" cy="200" r="104" fill="none" stroke="${inkHex}" stroke-width="2" />
  <text ${font} font-size="34" font-weight="800" letter-spacing="7" fill="${inkHex}">
    <textPath href="#ggsc-top" startOffset="50%" text-anchor="middle">GGS BEAUTY</textPath>
  </text>
  <text ${font} font-size="20" font-weight="700" letter-spacing="4" fill="${inkHex}">
    <textPath href="#ggsc-bottom" startOffset="50%" text-anchor="middle">GROOMING IS BETTER</textPath>
  </text>
  <circle cx="62" cy="200" r="5" fill="${inkHex}" />
  <circle cx="338" cy="200" r="5" fill="${inkHex}" />
  <text x="200" y="215" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="66" font-weight="700" letter-spacing="2" fill="${inkHex}">GGS</text>
  <line x1="150" y1="236" x2="250" y2="236" stroke="${inkHex}" stroke-width="2" />
  <text x="200" y="260" text-anchor="middle" ${font} font-size="14" font-weight="700" letter-spacing="3.5" fill="${inkHex}">GARUT</text>
</svg>`;
}

/**
 * Stamp-ready version of the owner's GGS Beauty logo: original emblem outlines (scissors over a
 * roof, two distinct crowns and interlocked GGS), with BEAUTY, SALON & SPA and a straight motto but
 * flattened to one ink colour with no gradients, bevels or sparkles, so a rubber-stamp
 * maker can cut it. Ø 40 mm, 1 unit = 0.1 mm.
 */
export const GGS_LOGO_STAMP = { diameterMm: 40, exportPx: Math.round((40 / 25.4) * 600) } as const;

export function buildLogoStampSvg(inkHex: string): string {
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="40mm" height="40mm" viewBox="0 0 400 400" role="img" aria-label="Stempel logo GGS Beauty Salon and Spa satu warna, diameter 4 cm">
  <circle cx="200" cy="200" r="193" fill="none" stroke="${inkHex}" stroke-width="8" />
  <circle cx="200" cy="200" r="182" fill="none" stroke="${inkHex}" stroke-width="2" />
  <g transform="translate(70 30) scale(0.515)" fill="${inkHex}">
    <path d="${GGS_LOGO_EMBLEM_PATH}" fill-rule="evenodd"><title>GGS</title></path>
  </g>
  <text x="200" y="280" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="46" font-weight="700" fill="${inkHex}">BEAUTY</text>
  <text x="200" y="305" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="24" font-weight="700" fill="${inkHex}">SALON &amp; SPA</text>
  <path d="M 91 317 H 190 M 210 317 H 309" fill="none" stroke="${inkHex}" stroke-width="2" />
  <path d="M 200 312 L 205 317 L 200 322 L 195 317 Z" fill="${inkHex}" />
  <text x="200" y="337" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="${inkHex}">GROOMING IS BETTER</text>
</svg>`;
}
