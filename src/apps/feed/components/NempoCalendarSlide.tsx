import { useEffect, useRef, useState, type RefObject } from 'react';
import chars from '@/assets/nempo-calendar/karakter-2027.png.asset.json';
import newsPhoto from '@/assets/nempo-calendar/pengumuman-2027.jpg.asset.json';
import { NempoFooter, NempoHeader } from './KalaMudaRecruitSlide';
import { FaWhatsapp, FaInstagram, FaGlobe } from '@/lib/brand-icons';
import { CALENDAR_CONTACT_SLIDE, NEMPO_SERVICES, CALENDAR_HOLIDAYS, CALENDAR_MONTHS, CALENDAR_ZODIAC, CALENDAR_EXTRA_NOTES, calendarDays, calendarSlideMonth } from './nempo-calendar';
import './NempoCalendarSlide.css';

const ZODIAC_ART = import.meta.glob<string>('@/assets/nempo-calendar/zodiak-*.png', { eager: true, import: 'default' });
const ZODIAC_SCENE = import.meta.glob<string>('@/assets/nempo-calendar/zodiak-scene-*.jpg', { eager: true, import: 'default' });
const zodiacScene = (month: number) => ZODIAC_SCENE[`/src/assets/nempo-calendar/zodiak-scene-${String(month).padStart(2, '0')}.jpg`];
const zodiacArt = (month: number) => ZODIAC_ART[`/src/assets/nempo-calendar/zodiak-${String(month).padStart(2, '0')}.png`];

export function NempoCalendarSlide({ slide, exportRef }: { slide: number; exportRef?: RefObject<HTMLElement | null> }) {
  const frame = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(1);
  useEffect(() => {
    const el = frame.current;
    if (!el) return;
    const observer = new ResizeObserver(() => setScale(el.clientWidth / 1080));
    observer.observe(el);
    return () => observer.disconnect();
  }, []);
  const month = calendarSlideMonth(slide);
  const contact = slide === CALENDAR_CONTACT_SLIDE;
  useEffect(() => {
    const url = new URL(window.location.href);
    if (url.searchParams.has('ncal')) return;
    url.searchParams.set('slide', String(slide));
    window.history.replaceState(null, '', url);
    document.title = `${slide} — ${contact ? 'Kontak & Layanan' : month ? CALENDAR_MONTHS[month - 1] + ' 2027' : 'Kalender 2027'} · NEMPO`;
  }, [slide, month, contact]);
  const holidays = CALENDAR_HOLIDAYS.filter(h => h.month === month);
  const source = `Sumber: SKB 3 Menteri 2027 · Kemenko PMK${month === 3 || month === 5 ? ' · Hari raya Islam mengikuti keputusan Menag.' : ''}`;
  return <div ref={frame} className="ncal-frame">
    <section ref={exportRef} className={`ncal-root kmt-root ${month || contact ? 'ncal-month' : 'ncal-cover'}`} style={{ transform: `scale(${scale})` }} aria-label={contact ? 'Kontak dan layanan NEMPO Garut' : month ? `Kalender ${CALENDAR_MONTHS[month - 1]} 2027` : 'Kalender libur nasional dan cuti bersama 2027'}>
      <NempoHeader badge={contact ? 'KONTAK & LAYANAN' : month ? `KALENDER 2027 · ${String(month).padStart(2, '0')}` : 'KALENDER 2027'} />
      {contact ? <>
        <div className="ncal-mtitle ncal-ctitle"><h2>Yuk, Ngobrol!</h2></div>
        <p className="ncal-csub">Rencanakan acara &amp; kebutuhan digitalmu di 2027 bareng NEMPO Garut.</p>
        <img className="ncal-mascot ncal-cmascot" src={zodiacArt(6)} alt="Karakter lucu NEMPO" width={1024} height={1024} />
        <div className="ncal-card ncal-ccard">
          <p className="ncal-chead">Layanan NEMPO</p>
          <div className="ncal-services">{NEMPO_SERVICES.map((s, i) => <div key={s.name} className="ncal-service"><b>{String(i + 1).padStart(2, '0')}</b><span><strong>{s.name}</strong>{s.desc}</span></div>)}</div>
          <div className="ncal-contacts">
            <span className="ncal-cp is-wa"><FaWhatsapp aria-hidden="true" /><span><small>Contact person</small>0857 2498 1356</span></span>
            <span className="ncal-cp"><FaGlobe aria-hidden="true" /><span><small>Website</small>nempogarut.com</span></span>
            <span className="ncal-cp"><FaInstagram aria-hidden="true" /><span><small>Instagram</small>@nempo.id</span></span>
          </div>
        </div>
      </> : month ? <>
        <div className="ncal-mtitle"><h2>{CALENDAR_MONTHS[month - 1]}</h2><span>2027</span></div>
        <p className="ncal-zodiac"><b>{CALENDAR_ZODIAC[month - 1]!.symbol}</b>Zodiak {CALENDAR_ZODIAC[month - 1]!.name}<i />{CALENDAR_ZODIAC[month - 1]!.range}</p>
        <img className="ncal-mascot" src={zodiacArt(month)} alt={`Maskot lucu zodiak ${CALENDAR_ZODIAC[month - 1]!.name}`} width={1024} height={1024} />
        <img className="ncal-scene" src={zodiacScene(month)} alt={`Ilustrasi pemandangan lucu bertema zodiak ${CALENDAR_ZODIAC[month - 1]!.name}`} width={1920} height={640} />
        <div className="ncal-card">
          <div className="ncal-grid">
            {['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'].map((d, i) => <div key={d} className={`ncal-weekday ${i === 0 ? 'ncal-sunday' : ''}`}>{d}</div>)}
            {calendarDays(month).map((day, i) => {
              const holiday = holidays.find(h => h.day === day);
              return <div key={i} className={`ncal-day ${i % 7 === 0 ? 'ncal-sunday' : ''} ${holiday?.kind === 'national' ? 'ncal-national' : holiday?.kind === 'leave' ? 'ncal-leave' : ''}`}>{day}</div>;
            })}
          </div>
          <div className="ncal-legend"><span><i />Libur nasional</span><span><i />Cuti bersama</span></div>
          <div className="ncal-notes">{holidays.length ? holidays.map(h => <p key={h.day} className={`ncal-note ${h.kind === 'leave' ? 'is-leave' : ''}`}><b>{h.day}</b>{h.label}</p>) : <p className="ncal-empty">Tidak ada libur nasional atau cuti bersama.</p>}</div>
          {CALENDAR_EXTRA_NOTES[month] && <p className="ncal-extra">{CALENDAR_EXTRA_NOTES[month]}</p>}
          <p className="ncal-source">{source}</p>
        </div>
      </> : <>
        <img className="ncal-cover-art" src={chars.url} alt="Ilustrasi karakter lucu NEMPO berdesakan seperti foto bareng" width={1086} height={1448} />
        <p className="ncal-cover-stats"><b>18</b> Hari libur nasional<i /><b>8</b> Cuti bersama<i /><b>26</b> Total hari libur</p>
        <div className="ncal-cover-print"><img className="ncal-cover-print-photo" src={newsPhoto.url} alt="Para menteri mengumumkan libur nasional dan cuti bersama 2027" width={890} height={400} /><p className="ncal-cover-print-cap">Foto: Kemenko PMK · SKB 3 Menteri 2027</p></div>
        <h2 className="ncal-cover-title"><em>Kalender</em><span>2027</span></h2>
      </>}
      <NempoFooter />
    </section>
  </div>;
}
