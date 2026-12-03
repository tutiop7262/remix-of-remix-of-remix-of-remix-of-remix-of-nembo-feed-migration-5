import { PrebuiltPngDownload } from './PrebuiltPngDownload';
import slide65 from '@/assets/nempo-calendar/slide-65.png.asset.json';
import slide66 from '@/assets/nempo-calendar/slide-66.png.asset.json';
import slide67 from '@/assets/nempo-calendar/slide-67.png.asset.json';
import slide68 from '@/assets/nempo-calendar/slide-68.png.asset.json';
import slide69 from '@/assets/nempo-calendar/slide-69.png.asset.json';
import slide70 from '@/assets/nempo-calendar/slide-70.png.asset.json';
import slide71 from '@/assets/nempo-calendar/slide-71.png.asset.json';
import slide72 from '@/assets/nempo-calendar/slide-72.png.asset.json';
import slide73 from '@/assets/nempo-calendar/slide-73.png.asset.json';
import slide74 from '@/assets/nempo-calendar/slide-74.png.asset.json';
import slide75 from '@/assets/nempo-calendar/slide-75.png.asset.json';
import slide76 from '@/assets/nempo-calendar/slide-76.png.asset.json';
import slide77 from '@/assets/nempo-calendar/slide-77.png.asset.json';
import slide78 from '@/assets/nempo-calendar/slide-78.png.asset.json';

const DOWNLOADS: Record<number, string> = {65:slide65.url,66:slide66.url,67:slide67.url,68:slide68.url,69:slide69.url,70:slide70.url,71:slide71.url,72:slide72.url,73:slide73.url,74:slide74.url,75:slide75.url,76:slide76.url,77:slide77.url,78:slide78.url};

export function NempoCalendarDownload({ slide }: { slide: number }) {
  const src = DOWNLOADS[slide];
  if (!src) return null;
  return <PrebuiltPngDownload src={src} fileName={`Nempo-Feed-${slide}-Kalender-2027.png`} label="Download PNG · 3×" className="inline-flex items-center gap-2 rounded-full bg-primary px-4 py-2 text-xs font-bold text-primary-foreground" />;
}
