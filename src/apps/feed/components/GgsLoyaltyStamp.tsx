import { Download, FileCode2, LoaderCircle } from 'lucide-react';
import { useMemo, useState } from 'react';
import { Button } from '@/components/ui/button';
import {
  GGS_LOYALTY_STAMP,
  STAMP_INK_PRESETS,
  STAMP_CARDS,
  STAMP_CARD,
  STAMP_CARD_EXPORT_PX,
  STAMP_SLOTS,
  buildLoyaltyStampSvg,
  buildStampCardSvg,
  buildCleanBrandStampSvg,
  buildLogoStampSvg,
  GGS_CLEAN_STAMP,
  GGS_LOGO_STAMP,
  type StampInkId,
  type StampCardSide,
  type StampCardAudience,
} from './ggs-loyalty-stamp';
import './GgsLoyaltyStamp.css';

const mmToCm = (mm: number) => (mm / 10).toFixed(mm % 10 === 0 ? 0 : 1).replace('.', ',');

const CARD_SIDES: readonly { id: StampCardSide; label: string; note: string }[] = [
  { id: 'front', label: 'Depan', note: 'Kartu nama' },
  { id: 'back', label: 'Belakang', note: '10 bulatan stempel' },
];

const FONT_CSS_URL = 'https://fonts.googleapis.com/css2?family=DM+Sans:wght@700;800&display=swap';
let embeddedFontCss: Promise<string> | null = null;

/** SVGs drawn through <img> cannot reach page web fonts, so DM Sans is inlined as data URIs for PNG export. */
function loadEmbeddedFontCss(): Promise<string> {
  embeddedFontCss ??= (async () => {
    const css = await (await fetch(FONT_CSS_URL)).text();
    const blocks = css.split('@font-face').slice(1).filter((b) => b.includes('U+0000-00FF'));
    const out = await Promise.all(blocks.map(async (block) => {
      const url = block.match(/url\((https:[^)]+)\)/)?.[1];
      if (!url) return '';
      const buf = await (await fetch(url)).arrayBuffer();
      let bin = '';
      const bytes = new Uint8Array(buf);
      for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
      return '@font-face' + block.replace(url, `data:font/woff2;base64,${btoa(bin)}`);
    }));
    return out.join('\n');
  })().catch(() => { embeddedFontCss = null; return ''; });
  return embeddedFontCss;
}

async function withEmbeddedFonts(markup: string): Promise<string> {
  const css = await loadEmbeddedFontCss();
  if (!css) return markup;
  return markup.replace(/(<svg[^>]*>)/, `$1<style>${css}</style>`);
}

export function GgsLoyaltyStamp() {
  const [audience, setAudience] = useState<StampCardAudience>('men');
  const [inkId, setInkId] = useState<StampInkId>('navy');
  const [isExportingPng, setIsExportingPng] = useState(false);
  const [exportError, setExportError] = useState<string | null>(null);

  const activeInk =
    STAMP_INK_PRESETS.find((preset) => preset.id === inkId) ?? {
      id: 'magenta', label: 'Magenta GGS', hex: '#b81559', note: 'Warna khas GGS',
    };

  const card = STAMP_CARDS[audience];
  const audienceSlug = audience === 'men' ? 'cowok' : 'cewek';

  const cardMarkup = useMemo(
    () => ({
      front: buildStampCardSvg(activeInk.hex, 'front', audience),
      back: buildStampCardSvg(activeInk.hex, 'back', audience),
    }),
    [activeInk.hex, audience],
  );

  const cardFileName = (side: StampCardSide, ext: string) =>
    `ggs-kartu-stempel-${audienceSlug}-${side === 'front' ? 'depan' : 'belakang'}-${STAMP_CARD.widthMm}x${STAMP_CARD.heightMm}mm-${activeInk.id}.${ext}`;

  const circleMarkup = useMemo(
    () => buildLoyaltyStampSvg(activeInk.hex),
    [activeInk.hex],
  );

  const cleanMarkup = useMemo(() => buildCleanBrandStampSvg(activeInk.hex), [activeInk.hex]);

  const logoMarkup = useMemo(() => buildLogoStampSvg(activeInk.hex), [activeInk.hex]);

  const downloadBlob = (blob: Blob, filename: string) => {
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 15_000);
  };

  const handleDownloadCardSvg = (side: StampCardSide) => {
    downloadBlob(
      new Blob([cardMarkup[side]], { type: 'image/svg+xml;charset=utf-8' }),
      cardFileName(side, 'svg'),
    );
  };

  const handleDownloadCircleSvg = () => {
    downloadBlob(
      new Blob([circleMarkup], { type: 'image/svg+xml;charset=utf-8' }),
      `ggs-stempel-10x-45mm-${activeInk.id}.svg`,
    );
  };

  const exportPng = async (markup: string, widthPx: number, heightPx: number, filename: string) => {
    const svgBlob = new Blob([await withEmbeddedFonts(markup)], { type: 'image/svg+xml;charset=utf-8' });
    const svgUrl = URL.createObjectURL(svgBlob);
    try {
      const img = new Image();
      await new Promise<void>((resolve, reject) => {
        img.onload = () => resolve();
        img.onerror = () => reject(new Error('Gagal merender gambar.'));
        img.src = svgUrl;
      });

      const canvas = document.createElement('canvas');
      canvas.width = widthPx;
      canvas.height = heightPx;
      const ctx = canvas.getContext('2d');
      if (!ctx) throw new Error('Kanvas ekspor tidak tersedia.');
      ctx.imageSmoothingEnabled = true;
      ctx.imageSmoothingQuality = 'high';
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, widthPx, heightPx);
      ctx.drawImage(img, 0, 0, widthPx, heightPx);

      const pngBlob = await new Promise<Blob>((resolve, reject) => {
        canvas.toBlob(
          (b) => (b ? resolve(b) : reject(new Error('Gagal membuat file PNG.'))),
          'image/png',
        );
      });
      downloadBlob(pngBlob, filename);
    } finally {
      URL.revokeObjectURL(svgUrl);
    }
  };

  const handleDownloadCardPng = async (side: StampCardSide) => {
    if (isExportingPng) return;
    setIsExportingPng(true);
    setExportError(null);
    try {
      await exportPng(
        cardMarkup[side],
        STAMP_CARD_EXPORT_PX.width,
        STAMP_CARD_EXPORT_PX.height,
        cardFileName(side, 'png'),
      );
    } catch {
      setExportError('PNG kartu gagal dibuat. Silakan coba lagi.');
    } finally {
      setIsExportingPng(false);
    }
  };

  const handleDownloadCirclePng = async () => {
    if (isExportingPng) return;
    setIsExportingPng(true);
    setExportError(null);
    try {
      await exportPng(
        circleMarkup,
        GGS_LOYALTY_STAMP.exportPx,
        GGS_LOYALTY_STAMP.exportPx,
        `ggs-stempel-10x-45mm-600dpi-${activeInk.id}.png`,
      );
    } catch {
      setExportError('PNG stempel gagal dibuat. Silakan coba lagi.');
    } finally {
      setIsExportingPng(false);
    }
  };

  return (
    <section className="ggst-root" aria-label="Kartu stempel pelanggan ukuran kartu nama, bolak-balik">
      <header className="ggst-header">
        <p className="ggst-eyebrow">KARTU STEMPEL PELANGGAN · {audience === 'men' ? 'KHUSUS COWOK' : 'KHUSUS CEWEK'}</p>
        <h1 className="ggst-title">
          {card.brand} · Kartu Nama Bolak-Balik 9 × 5,5 cm
        </h1>
        <p className="ggst-meta">
          Depan kartu nama, belakang 10 stempel · datang 10× {audience === 'men' ? 'gratis cukur' : 'gratis creambath'}
        </p>
      </header>

      <div className="ggst-inks" role="group" aria-label="Pilih kartu pelanggan">
        {(['women', 'men'] as const).map((option) => (
          <Button key={option} variant="unstyled" size="unstyled" className="ggst-ink-btn"
            aria-pressed={audience === option}
            onClick={() => {
              setAudience(option);
              setInkId(option === 'men' ? 'navy' : 'magenta');
              setExportError(null);
            }}>
            {option === 'men' ? 'Cowok' : 'Cewek'}
          </Button>
        ))}
      </div>

      <div className="ggst-size">
        <div className="ggst-size-box">
          <span className="ggst-size-label">Lebar kartu</span>
          <strong className="ggst-size-value">{mmToCm(STAMP_CARD.widthMm)} cm</strong>
          <span className="ggst-size-sub">{STAMP_CARD.widthMm} mm</span>
        </div>
        <div className="ggst-size-box">
          <span className="ggst-size-label">Tinggi kartu</span>
          <strong className="ggst-size-value">{mmToCm(STAMP_CARD.heightMm)} cm</strong>
          <span className="ggst-size-sub">{STAMP_CARD.heightMm} mm</span>
        </div>
      </div>

      {exportError && (
        <p className="text-xs font-semibold text-destructive" role="alert">
          {exportError}
        </p>
      )}

      <div className="ggst-inks" role="group" aria-label="Pilih warna tinta stempel">
        {STAMP_INK_PRESETS.map((preset) => (
          <button
            key={preset.id}
            type="button"
            aria-pressed={preset.id === activeInk.id}
            onClick={() => setInkId(preset.id)}
            className="ggst-ink-btn"
          >
            <span
              className="ggst-ink-dot"
              style={{ backgroundColor: preset.hex }}
              aria-hidden="true"
            />
            {preset.label}
          </button>
        ))}
      </div>

      {CARD_SIDES.map((side) => (
        <section key={side.id} className="ggst-card-side" aria-label={`Sisi ${side.label.toLowerCase()} kartu`}>
          <h2 className="ggst-card-side-title">
            {side.label} <span>· {side.note}</span>
          </h2>
          <div
            className="ggst-card-svg"
            data-testid={`ggst-card-${side.id}`}
            // The generated print file is shown as-is so the preview equals the download.
            dangerouslySetInnerHTML={{ __html: cardMarkup[side.id] }}
          />
          <div className="ggst-actions">
            <button
              type="button"
              onClick={() => void handleDownloadCardPng(side.id)}
              disabled={isExportingPng}
              className="ggst-btn ggst-btn--primary"
            >
              {isExportingPng ? (
                <LoaderCircle className="h-4 w-4 animate-spin" aria-hidden="true" />
              ) : (
                <Download className="h-4 w-4" aria-hidden="true" />
              )}
              {isExportingPng ? 'Menyiapkan PNG…' : `Download PNG ${side.label} · ${STAMP_CARD.exportDpi} DPI`}
            </button>
            <button
              type="button"
              onClick={() => handleDownloadCardSvg(side.id)}
              className="ggst-btn ggst-btn--secondary"
            >
              <FileCode2 className="h-4 w-4" aria-hidden="true" />
              Download SVG {side.label}
            </button>
          </div>
        </section>
      ))}

      <div className="ggst-ruler ggst-ruler--strip" aria-label="Ukuran cetak kartu">
        <span className="ggst-ruler-line" aria-hidden="true" />
        <span>
          {STAMP_CARD.widthMm} × {STAMP_CARD.heightMm} mm · {STAMP_CARD.exportDpi} DPI ·{' '}
          {STAMP_CARD.count} bulatan Ø {STAMP_CARD.circleMm} mm
        </span>
        <span className="ggst-ruler-line" aria-hidden="true" />
      </div>

      <section className="ggst-circle-details" aria-label="Stempel GGS Beauty bersih">
        <h3 className="ggst-circle-summary">Stempel GGS Beauty bersih · Ø 4 cm</h3>
        <div className="ggst-stage">
          <div className="ggst-svg-wrap" dangerouslySetInnerHTML={{ __html: cleanMarkup }} />
        </div>
        <div className="ggst-actions">
          <button
            type="button"
            className="ggst-btn"
            onClick={() => void exportPng(cleanMarkup, GGS_CLEAN_STAMP.exportPx, GGS_CLEAN_STAMP.exportPx, `ggs-beauty-stempel-bersih-40mm-600dpi-${activeInk.id}.png`)}
          >
            <Download className="h-4 w-4" aria-hidden="true" />
            Download PNG · 600 DPI (4 cm)
          </button>
          <button
            type="button"
            className="ggst-btn ggst-btn--secondary"
            onClick={() => downloadBlob(new Blob([cleanMarkup], { type: 'image/svg+xml;charset=utf-8' }), `ggs-beauty-stempel-bersih-40mm-${activeInk.id}.svg`)}
          >
            <FileCode2 className="h-4 w-4" aria-hidden="true" />
            Download SVG · 40 mm
          </button>
        </div>
      </section>

      <section className="ggst-circle-details" aria-label="Stempel logo GGS Beauty untuk cetak">
        <h3 className="ggst-circle-summary">Stempel logo GGS Beauty · Ø 4 cm (satu warna, siap cetak)</h3>
        <div className="ggst-stage">
          <div className="ggst-svg-wrap" dangerouslySetInnerHTML={{ __html: logoMarkup }} />
        </div>
        <div className="ggst-actions">
          <Button variant="unstyled" size="unstyled"
            type="button"
            className="ggst-btn"
            onClick={() => void exportPng(logoMarkup, GGS_LOGO_STAMP.exportPx, GGS_LOGO_STAMP.exportPx, `ggs-beauty-stempel-logo-40mm-600dpi-${activeInk.id}.png`)}
          >
            <Download className="h-4 w-4" aria-hidden="true" />
            Download PNG · 600 DPI (4 cm)
          </Button>
          <Button variant="unstyled" size="unstyled"
            type="button"
            className="ggst-btn ggst-btn--secondary"
            onClick={() => downloadBlob(new Blob([logoMarkup], { type: 'image/svg+xml;charset=utf-8' }), `ggs-beauty-stempel-logo-40mm-${activeInk.id}.svg`)}
          >
            <FileCode2 className="h-4 w-4" aria-hidden="true" />
            Download SVG · 40 mm
          </Button>
        </div>
      </section>

      <details className="ggst-circle-details">
        <summary className="ggst-circle-summary">
          Satu bulatan stempel Ø 4,5 cm (untuk tukang stempel)
        </summary>
        <div className="ggst-stage">
          <div className="ggst-svg-wrap">
            <svg
              viewBox="0 0 450 450"
              role="img"
              aria-label="Pratinjau stempel bulat 4,5 cm dengan 10 slot stempel pelanggan"
            >
              <defs>
                <path id="ggst-preview-top" d="M 47,225 A 178,178 0 1,1 403,225" />
                <path id="ggst-preview-bottom" d="M 38,225 A 187,187 0 0,0 412,225" />
              </defs>
              <circle cx="225" cy="225" r="219" fill="none" stroke={activeInk.hex} strokeWidth="6" />
              <circle cx="225" cy="225" r="208" fill="none" stroke={activeInk.hex} strokeWidth="2" />
              <circle cx="225" cy="225" r="158" fill="none" stroke={activeInk.hex} strokeWidth="2" />
              <circle
                cx="225"
                cy="225"
                r="152"
                fill="none"
                stroke={activeInk.hex}
                strokeWidth="1.2"
                strokeDasharray="3 3.5"
              />

              <text
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="21.5"
                fontWeight="800"
                letterSpacing="2.6"
                fill={activeInk.hex}
              >
                <textPath href="#ggst-preview-top" startOffset="50%" textAnchor="middle">
                  ★ {GGS_LOYALTY_STAMP.brand} ★
                </textPath>
              </text>
              <text
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="16"
                fontWeight="700"
                letterSpacing="1.6"
                fill={activeInk.hex}
              >
                <textPath href="#ggst-preview-bottom" startOffset="50%" textAnchor="middle">
                  {GGS_LOYALTY_STAMP.subtitle}
                </textPath>
              </text>

              <text
                x="225"
                y="122"
                textAnchor="middle"
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="19"
                fontWeight="800"
                letterSpacing="2"
                fill={activeInk.hex}
              >
                {GGS_LOYALTY_STAMP.innerHeading}
              </text>
              <line x1="154" y1="133" x2="296" y2="133" stroke={activeInk.hex} strokeWidth="1.6" />

              {STAMP_SLOTS.map(({ number, cx, cy, isReward }) => (
                <g key={number}>
                  <circle
                    cx={cx}
                    cy={cy}
                    r="19"
                    fill={isReward ? activeInk.hex : 'none'}
                    stroke={activeInk.hex}
                    strokeWidth="2.4"
                  />
                  {isReward && (
                    <circle
                      cx={cx}
                      cy={cy}
                      r="15"
                      fill="none"
                      stroke="#ffffff"
                      strokeWidth="1.4"
                      strokeDasharray="2.4 2"
                    />
                  )}
                  <text
                    x={cx}
                    y={cy + 1}
                    textAnchor="middle"
                    dominantBaseline="central"
                    fontFamily="'DM Sans', Arial, sans-serif"
                    fontSize="14.5"
                    fontWeight={isReward ? '800' : '700'}
                    fill={isReward ? '#ffffff' : activeInk.hex}
                  >
                    {number}
                  </text>
                </g>
              ))}

              <line x1="112" y1="252" x2="338" y2="252" stroke={activeInk.hex} strokeWidth="1.8" />
              <text
                x="225"
                y="275"
                textAnchor="middle"
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="13.5"
                fontWeight="800"
                letterSpacing="1.4"
                fill={activeInk.hex}
              >
                {GGS_LOYALTY_STAMP.rewardLead}
              </text>
              <text
                x="225"
                y="301"
                textAnchor="middle"
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="14.5"
                fontWeight="800"
                letterSpacing="0.4"
                fill={activeInk.hex}
              >
                {GGS_LOYALTY_STAMP.femaleReward}
              </text>
              <text
                x="225"
                y="324"
                textAnchor="middle"
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="14.5"
                fontWeight="800"
                letterSpacing="0.4"
                fill={activeInk.hex}
              >
                {GGS_LOYALTY_STAMP.maleReward}
              </text>
              <text
                x="225"
                y="346"
                textAnchor="middle"
                fontFamily="'DM Sans', Arial, sans-serif"
                fontSize="10.5"
                fontWeight="700"
                letterSpacing="1.4"
                fill={activeInk.hex}
              >
                ★ TERIMA KASIH ★
              </text>
            </svg>
          </div>
          <div className="ggst-ruler" aria-label="Ukuran cetak diameter 4,5 sentimeter">
            <span className="ggst-ruler-line" aria-hidden="true" />
            <span>
              Ø 4,5 cm (45 mm) · {GGS_LOYALTY_STAMP.exportPx}×{GGS_LOYALTY_STAMP.exportPx} px @ 600 DPI
            </span>
            <span className="ggst-ruler-line" aria-hidden="true" />
          </div>
        </div>
        <div className="ggst-actions">
          <button
            type="button"
            onClick={handleDownloadCirclePng}
            disabled={isExportingPng}
            className="ggst-btn ggst-btn--primary"
          >
            {isExportingPng ? (
              <LoaderCircle className="h-4 w-4 animate-spin" aria-hidden="true" />
            ) : (
              <Download className="h-4 w-4" aria-hidden="true" />
            )}
            {isExportingPng ? 'Menyiapkan PNG…' : 'Download PNG · 600 DPI (4,5 cm)'}
          </button>
          <button
            type="button"
            onClick={handleDownloadCircleSvg}
            className="ggst-btn ggst-btn--secondary"
          >
            <FileCode2 className="h-4 w-4" aria-hidden="true" />
            Download SVG · 45 mm
          </button>
        </div>
      </details>

      <p className="ggst-note">
        Kartu {mmToCm(STAMP_CARD.widthMm)} × {mmToCm(STAMP_CARD.heightMm)} cm dicetak bolak-balik: sisi{' '}
        <strong>depan</strong> kartu nama, sisi <strong>belakang</strong> {STAMP_CARD.count} bulatan stempel
        Ø {STAMP_CARD.circleMm} mm. Unduh kedua sisi sebagai <strong>SVG</strong> atau{' '}
        <strong>PNG {STAMP_CARD.exportDpi} DPI</strong>, lalu minta percetakan mencetaknya bolak-balik.
      </p>
    </section>
  );
}
