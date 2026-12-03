import { weekdayId } from './nempo-bajidoran';

/**
 * NEMPO Feed slide 79 — New Year's Eve engagement post as a neon night poster:
 * "Tahun Baruan, kamu ke mana?" with numbered answers followers pick in the comments.
 */
export const NEMPO_TAHUN_BARU_SLIDE = 79;

/** Prebuilt PNG, captured from the preview at 1080 CSS px × 3. */
export const NTB_EXPORT = { width: 3240, height: 4320 } as const;

export type TahunBaruIcon = 'grill' | 'coffee' | 'firework' | 'pillow';

const iso = '2026-12-31';

export const nempoTahunBaru = {
  kicker: 'Malam tahun baru',
  newYear: '2027',
  headline: { lead: 'Tahun Baruan,', accent: 'kamu ke mana?' },
  subtitle: 'Pilih satu agenda, terus tulis nomornya di kolom komentar ya!',
  pickLabel: 'Pilih agendamu',
  options: [
    { label: 'Bakar-bakaran bareng keluarga', icon: 'grill' },
    { label: 'Nongkrong bareng temen', icon: 'coffee' },
    { label: 'Nonton kembang api', icon: 'firework' },
    { label: 'Rebahan di rumah aja', icon: 'pillow' },
  ] as ReadonlyArray<{ label: string; icon: TahunBaruIcon }>,
  cta: { title: 'Tulis nomornya di komentar', note: 'Tag temen tahun baruanmu!' },
  date: { weekday: weekdayId(iso), day: '31', month: 'Desember', year: '2026', iso },
} as const;
