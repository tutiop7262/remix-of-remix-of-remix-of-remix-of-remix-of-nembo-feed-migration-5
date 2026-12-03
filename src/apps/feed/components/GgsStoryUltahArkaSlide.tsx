import { useState, type RefObject } from 'react';
import { Volume2, VolumeX } from 'lucide-react';
import { Button } from '@/components/ui/button';
import ultahVideo from '@/assets/ggs-story-10-ultah-ade-arka-hd.mp4.asset.json';

/** GGS Story slide 10 (9:16): Ade Arka's 4th-birthday animation; the same MP4 is the download. */
export function GgsStoryUltahArkaSlide({ exportRef }: { exportRef?: RefObject<HTMLElement | null> }) {
  const [muted, setMuted] = useState(true);
  return (
    <main ref={exportRef as RefObject<HTMLElement | null>} className="relative aspect-[9/16] w-full bg-black" aria-label="GGS Story slide 10 — Selamat ulang tahun ke-4, Ade Arka">
      <video className="block h-full w-full object-contain" src={ultahVideo.url} autoPlay muted={muted} loop playsInline preload="auto" width={1080} height={1920} />
      <Button variant="secondary" size="icon" className="absolute bottom-3 right-3" aria-label={muted ? 'Nyalakan suara' : 'Matikan suara'} onClick={() => setMuted(v => !v)}>
        {muted ? <VolumeX /> : <Volume2 />}
      </Button>
    </main>
  );
}
