import { useEffect, useRef, useState, type RefObject } from 'react';
import { BedDouble, Coffee, Flame } from 'lucide-react';
import backdrop from '@/assets/nempo-feed-79/latar-neon.jpg';
import title from '@/assets/nempo-feed-79/judul-neon.png';
import { NempoFooter, NempoHeader } from './KalaMudaRecruitSlide';
import { nempoTahunBaru as P, type TahunBaruIcon } from './nempo-tahun-baru';
import './NempoCalendarSlide.css';
import './NempoTahunBaruSlide.css';

/** Firework burst drawn as rays, in the same outline weight as the lucide icons beside it. */
function Firework(props: { 'aria-hidden'?: boolean | 'true' }) {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" {...props}>
      {Array.from({ length: 8 }, (_, i) => (
        <line key={i} x1="12" y1={i % 2 ? 6.5 : 7.5} x2="12" y2={i % 2 ? 3.5 : 1.5} transform={`rotate(${i * 45} 12 12)`} />
      ))}
      <circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none" />
    </svg>
  );
}

const ICONS: Record<TahunBaruIcon, typeof Coffee | typeof Firework> = { grill: Flame, coffee: Coffee, firework: Firework, pillow: BedDouble };
const TONES = ['pink', 'yellow', 'cyan', 'violet'] as const;

/**
 * NEMPO Feed slide 79 (3:4): "Tahun Baruan, kamu ke mana?" New Year's Eve engagement post as a neon
 * night poster — light-painted title lettering over a firework sky, numbered answers in neon tiles
 * and the comment call written on the rising moon, between the shared NEMPO header and footer.
 */
export function NempoTahunBaruSlide({ exportRef }: { exportRef?: RefObject<HTMLElement | null> }) {
  const frame = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(1);
  useEffect(() => {
    const el = frame.current;
    if (!el) return;
    const observer = new ResizeObserver(() => setScale(el.clientWidth / 1080));
    observer.observe(el);
    return () => observer.disconnect();
  }, []);
  const { headline, options, cta, date } = P;
  return (
    <div ref={frame} className="ncal-frame">
      <section
        ref={exportRef as RefObject<HTMLElement>}
        className="ncal-root kmt-root ncal-month ntb-root"
        style={{ transform: `scale(${scale})` }}
        aria-label={`${headline.lead} ${headline.accent} ${options.map((o, i) => `${i + 1}. ${o.label}`).join(', ')}. ${cta.title}.`}
      >
        <img className="ntb-backdrop" src={backdrop} alt="" width={1104} height={1472} />
        <NempoHeader badge={`${date.weekday}, ${date.day} ${date.month} ${date.year}`} />
        <h2 className="ntb-title"><img src={title} alt={`${headline.lead} ${headline.accent}`} width={1472} height={905} /></h2>
        <ol className="ntb-options">
          {options.map((o, i) => {
            const Icon = ICONS[o.icon];
            return (
              <li key={o.label} className={`ntb-option ntb-option--${TONES[i]}`}>
                <b>{i + 1}</b>
                <strong>{o.label}</strong>
                <Icon aria-hidden="true" />
              </li>
            );
          })}
        </ol>
        <p className="ntb-cta"><strong>{cta.title}</strong><span>{cta.note}</span></p>
        <NempoFooter />
      </section>
    </div>
  );
}
