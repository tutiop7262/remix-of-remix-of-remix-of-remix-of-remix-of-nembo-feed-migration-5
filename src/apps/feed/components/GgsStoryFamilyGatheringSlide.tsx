import type { RefObject } from 'react';
import artwork from '@/assets/ggs-story-11-family-gathering.png.asset.json';

export function GgsStoryFamilyGatheringSlide({
  exportRef,
}: {
  exportRef: RefObject<HTMLElement | null>;
}) {
  return (
    <section
      ref={exportRef}
      aria-label="GGS Story Family Gathering Pangalengan 2026–2027"
      className="relative aspect-[9/16] w-full overflow-hidden"
    >
      <img
        src={artwork.url}
        alt="Family Gathering GGS Hair Studio Pangalengan 2026–2027, tanggal 9–10 Desember 2026: enam karyawan cewek rafting berhelm pink, empat karyawan cowok di jeep, dan logo GGS Beauty serta Barber Hairstudio."
        width={1008}
        height={1792}
        draggable={false}
        className="block h-full w-full object-contain"
      />
    </section>
  );
}