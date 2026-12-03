import type { RefObject } from 'react';
import logo from '@/assets/ggs-beauty-logo-card.png';
import photo from '@/assets/ggs-story-12-creambath-photo-original.jpg.asset.json';
import './GgsStoryPromosSlide.css';
import './GgsStoryReelsCoverSlide.css';

/** GGS Story 12: the full GGS Feed cover stays intact in the centred 3:4 crop. */
export function GgsStoryReelsCoverSlide({
  exportRef,
}: {
  exportRef: RefObject<HTMLElement | null>;
}) {
  return (
    <section
      ref={exportRef}
      aria-label="GGS Story sampul Reels Creambath Start 80.000"
      className="ggsp-root ggscr-root"
    >
      <p className="ggscr-story-note ggscr-story-note--top" aria-hidden="true">
        Your style · your crown
      </p>
      <div className="ggscr-feed">
        <img
          className="ggscr-photo"
          src={photo.url}
          alt="Tim GGS Beauty berdiri bersama di salon"
          width={720}
          height={1280}
          draggable={false}
        />
        <div className="ggscr-shade" aria-hidden="true" />
        <header className="ggsp-header">
          <img className="ggsp-logo" src={logo} alt="GGS Beauty Salon & Spa" />
          <p className="ggsp-motto">
            Grooming is better
            <em>your style, your crown</em>
          </p>
        </header>
        <section className="ggscr-copy" aria-label="Creambath mulai Rp 80.000">
          <div className="ggscr-heading">
            <p className="ggscr-kicker">Hair treatment</p>
            <h2 className="ggscr-title">Creambath</h2>
            <p className="ggscr-subtitle">Rilekskan rambut, segarkan penampilan.</p>
          </div>
          <p className="ggscr-price">
            <span>Start</span>
            <strong><small>Rp</small>80.000</strong>
          </p>
        </section>
        <footer className="ggsp-footer">
          <span>@ggsbeauty.hair.co</span>
          <strong>BOOKING <em>NOW</em></strong>
          <span>0823-4277-7723</span>
        </footer>
      </div>
      <p className="ggscr-story-note ggscr-story-note--bottom" aria-hidden="true">
        Grooming is better
      </p>
    </section>
  );
}
