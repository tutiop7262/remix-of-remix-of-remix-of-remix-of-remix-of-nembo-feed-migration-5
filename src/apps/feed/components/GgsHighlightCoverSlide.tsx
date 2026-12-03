import type { Ref } from 'react';
import cover from '@/assets/ggs-feed-70-highlight-my-ggs-kuncir.png.asset.json';

/** GGS Feed slide 70: Instagram highlight cover "My GGS"; the same file is the download. */
export function GgsHighlightCoverSlide({ exportRef }: { exportRef?: Ref<HTMLElement> }) {
  return (
    <section ref={exportRef} aria-label="GGS Feed sampul highlight My GGS" style={{ position: 'relative', width: '100%', aspectRatio: '3 / 4', overflow: 'hidden' }}>
      <img src={cover.url} alt="Sampul highlight My GGS: rambut pink 3D kuncir dua berpita dengan tulisan My GGS" width={1080} height={1440} style={{ display: 'block', width: '100%', height: '100%', objectFit: 'cover' }} />
    </section>
  );
}
