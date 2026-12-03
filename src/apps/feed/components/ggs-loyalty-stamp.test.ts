import { describe, expect, it } from 'vitest';
import {
  buildCleanBrandStampSvg,
  buildLogoStampSvg,
  GGS_LOGO_STAMP,
  GGS_LOYALTY_STAMP,
  GGS_BEAUTY_CARD,
  GGS_MEN_CARD,
  STAMP_CARD,
  STAMP_CARD_CELLS,
  STAMP_CARD_EXPORT_PX,
  STAMP_SLOTS,
  buildLoyaltyStampSvg,
  buildStampCardSvg,
  stampCardLabelY,
} from './ggs-loyalty-stamp';

describe('GGS 10-stamp round loyalty stamp spec', () => {
  it('sets exact physical diameter to 4.5 cm (45 mm) and 600 DPI export size', () => {
    expect(GGS_LOYALTY_STAMP.diameterCm).toBe(4.5);
    expect(GGS_LOYALTY_STAMP.diameterMm).toBe(45);
    expect(GGS_LOYALTY_STAMP.exportDpi).toBe(600);
    expect(GGS_LOYALTY_STAMP.exportPx).toBe(1063);
  });

  it('creates exactly 10 numbered stamp slots with slot 10 marked as the reward', () => {
    expect(STAMP_SLOTS).toHaveLength(10);
    expect(STAMP_SLOTS.map((s) => s.number)).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
    expect(STAMP_SLOTS.filter((s) => s.isReward).map((s) => s.number)).toEqual([10]);
  });

  it('includes both women free creambath and men free haircut rewards in the 45 mm SVG', () => {
    const svg = buildLoyaltyStampSvg('#111111');
    expect(svg).toContain('width="45mm"');
    expect(svg).toContain('height="45mm"');
    expect(svg).toContain('CEWEK • GRATIS CREAMBATH');
    expect(svg).toContain('COWOK • GRATIS CUKUR');
    expect(svg).toContain('10 STEMPEL');
    expect(svg).not.toMatch(/&(?!amp;|lt;|gt;|quot;|apos;|#)/);
  });
});

describe('GGS loyalty card at business-card size, printed on both sides', () => {
  it('awards men a free haircut after exactly ten visits', () => {
    expect(GGS_MEN_CARD.visitsRequired).toBe(10);
    expect(GGS_MEN_CARD.reward).toBe('GRATIS CUKUR');
  });

  it('awards women a free creambath after ten visits', () => {
    expect(GGS_BEAUTY_CARD.visitsRequired).toBe(10);
    expect(GGS_BEAUTY_CARD.reward).toBe('GRATIS CREAMBATH');
  });

  it('uses the men’s own WhatsApp contact rather than the women’s', () => {
    expect(GGS_MEN_CARD.whatsapp).toBe('0813-3335-9200');
    expect(GGS_MEN_CARD.whatsapp).not.toBe(GGS_BEAUTY_CARD.whatsapp);
  });

  it('uses the men’s own Instagram contact rather than the women’s', () => {
    expect(GGS_MEN_CARD.instagram).toBe('@hairstudio.ggs.grt');
    expect(GGS_MEN_CARD.instagram).not.toBe(GGS_BEAUTY_CARD.instagram);
  });

  it('makes both sides exactly business-card size, 90 mm × 55 mm', () => {
    expect(STAMP_CARD.widthMm).toBe(90);
    expect(STAMP_CARD.heightMm).toBe(55);
    for (const side of ['front', 'back'] as const) {
      const svg = buildStampCardSvg('#111111', side, 'men');
      expect(svg).toContain('width="90mm" height="55mm"');
      expect(svg).not.toMatch(/&(?!amp;|lt;|gt;|quot;|apos;|#)/);
    }
    expect(STAMP_CARD_EXPORT_PX).toEqual({ width: 2126, height: 1299 });
  });

  it('puts the name card on the front: logo and contacts, no stamp circles', () => {
    const svg = buildStampCardSvg('#0f2942', 'front', 'men');
    expect(svg).toContain('<title>Logo GGS Barber</title>');
    expect(svg).toContain('>0813-3335-9200</text>');
    expect(svg).toContain('>@hairstudio.ggs.grt</text>');
    expect(svg).not.toContain('>POIN</text>');
    expect(svg).not.toContain('0823-4277-7723');
  });

  it('uses each audience’s own logo on the front, never the other one', () => {
    const logoOf = (audience: 'women' | 'men') =>
      buildStampCardSvg('#111111', 'front', audience).match(/<image href="([^"]+)" x="[\d.]+" y="[\d.]+" width="[\d.]+" height="[\d.]+" preserveAspectRatio/)?.[1];
    expect(logoOf('women')).toBeTruthy();
    expect(logoOf('men')).toBeTruthy();
    expect(logoOf('women')).not.toBe(logoOf('men'));
    expect(buildStampCardSvg('#111111', 'front', 'women')).toContain('<title>Logo GGS Beauty</title>');
  });

  it('shows a hair silhouette in the background of both sides', () => {
    for (const side of ['front', 'back'] as const) {
      for (const audience of ['women', 'men'] as const) {
        expect(buildStampCardSvg('#0f2942', side, audience)).toContain('<title>Siluet rambut</title>');
      }
    }
  });

  it('puts ten stamp circles and the reward on the back', () => {
    const svg = buildStampCardSvg('#b81559', 'back', 'women');
    expect(STAMP_CARD_CELLS).toHaveLength(10);
    STAMP_CARD_CELLS.forEach((cell) => expect(svg).toContain(`>${cell.number}</text>`));
    expect(svg).toContain('SETELAH 10× KUNJUNGAN');
    expect(svg).toContain('GRATIS CREAMBATH');
  });

  it('keeps every stamp circle inside the card without overlapping its neighbours', () => {
    const r = STAMP_CARD.circleMm / 2;
    STAMP_CARD_CELLS.forEach((a, i) => {
      expect(a.cx - r).toBeGreaterThanOrEqual(3);
      expect(a.cx + r).toBeLessThanOrEqual(STAMP_CARD.widthMm - 3);
      expect(a.cy - r).toBeGreaterThanOrEqual(STAMP_CARD.bandMm);
      expect(a.cy + r).toBeLessThanOrEqual(STAMP_CARD.heightMm - 3);
      STAMP_CARD_CELLS.slice(i + 1).forEach((b) => {
        expect(Math.hypot(a.cx - b.cx, a.cy - b.cy)).toBeGreaterThan(STAMP_CARD.circleMm);
      });
    });
  });

  it('gives every stamp a blank POIN field for the admin, above the circle', () => {
    const svg = buildStampCardSvg('#a51750', 'back', 'women');
    expect(svg.match(/>POIN<\/text>/g)).toHaveLength(10);
    STAMP_CARD_CELLS.forEach((cell) => {
      const labelBottom = stampCardLabelY(cell.cy) + 0.55;
      expect(labelBottom).toBeLessThan(cell.cy - STAMP_CARD.circleMm / 2);
      expect(stampCardLabelY(cell.cy) - 1.85).toBeGreaterThan(STAMP_CARD.bandMm);
    });
  });

  it('prints no text below the stamp circles on the back', () => {
    const svg = buildStampCardSvg('#b81559', 'back', 'women');
    const lowestCircle = Math.max(...STAMP_CARD_CELLS.map((c) => c.cy + STAMP_CARD.circleMm / 2));
    const textYs = [...svg.matchAll(/<text x="[^"]+" y="([\d.]+)"/g)].map((m) => Number(m[1]));
    expect(textYs.length).toBeGreaterThan(10);
    textYs.forEach((y) => expect(y).toBeLessThan(lowestCircle));
  });

  it('keeps the keep-the-card message off the card entirely', () => {
    for (const side of ['front', 'back'] as const) {
      expect(buildStampCardSvg('#b81559', side, 'women')).not.toContain('sayangku');
    }
  });

  it('makes the clean GGS Beauty stamp 40 mm so it fits inside a 45 mm card circle', () => {
    const svg = buildCleanBrandStampSvg('#111111');
    expect(svg).toContain('width="40mm" height="40mm"');
    expect(svg).toContain('>GGS BEAUTY</textPath>');
  });

  it('keeps the logo stamp 40 mm and carries every word of the owner’s logo', () => {
    expect(GGS_LOGO_STAMP.diameterMm).toBe(40);
    expect(GGS_LOGO_STAMP.exportPx).toBe(945);
    const svg = buildLogoStampSvg('#111111');
    expect(svg).toContain('width="40mm" height="40mm"');
    expect(svg).toContain('<title>GGS</title>');
    expect(svg).toContain('>BEAUTY</text>');
    expect(svg).toContain('>SALON &amp; SPA</text>');
    expect(svg).toContain('GROOMING IS BETTER');
  });

  it('flattens the logo stamp to one ink colour with no gradient, bevel or sparkle', () => {
    const svg = buildLogoStampSvg('#b81559');
    expect(svg).not.toMatch(/linearGradient|radialGradient|<filter|<image|opacity=/i);
    expect([...new Set(svg.match(/#[0-9a-fA-F]{6}/g) ?? [])]).toEqual(['#b81559']);
  });
});

describe('GGS card contact icons', () => {
  it('keeps every contact icon upright and centred on its white disc', () => {
    for (const audience of ['women', 'men'] as const) {
      const svg = buildStampCardSvg('#0f2a44', 'front', audience);
      const discs = [...svg.matchAll(/<circle cx="54\.5" cy="([\d.]+)" r="2\.7" fill="#ffffff"\/>\s*<g transform="translate\(54\.5 ([\d.]+)\) scale\([\d.]+\) translate\(-12 -12\)"/g)];
      expect(discs).toHaveLength(3);
      for (const disc of discs) expect(disc[1]).toBe(disc[2]);
      expect(svg).not.toMatch(/rotate\(|skew/);
    }
  });
});
