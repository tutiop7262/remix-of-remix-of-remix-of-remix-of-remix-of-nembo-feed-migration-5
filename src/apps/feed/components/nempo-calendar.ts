export const CALENDAR_YEAR = 2027;
export const CALENDAR_SLIDES = Array.from({ length: 14 }, (_, i) => 65 + i);
/** Closing slide after December: contact person + NEMPO services. */
export const CALENDAR_CONTACT_SLIDE = 78;
export const CALENDAR_MONTHS = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'] as const;
export const CALENDAR_SOURCE = 'https://www.kemenkopmk.go.id/pemerintah-tetapkan-18-hari-libur-nasional-dan-8-cuti-bersama-tahun-2027';
export const CALENDAR_SKB = 'https://jdih.kemnaker.go.id/asset/data_puu/2026skb003.pdf';
export type CalendarHoliday = { month: number; day: number; label: string; kind: 'national' | 'leave' };
export const CALENDAR_HOLIDAYS: readonly CalendarHoliday[] = [
  { month: 1, day: 1, label: 'Tahun Baru 2027 Masehi', kind: 'national' },
  { month: 1, day: 5, label: 'Isra Mikraj Nabi Muhammad SAW', kind: 'national' },
  { month: 2, day: 5, label: 'Cuti bersama Imlek', kind: 'leave' },
  { month: 2, day: 6, label: 'Tahun Baru Imlek 2578 Kongzili', kind: 'national' },
  { month: 3, day: 8, label: 'Hari Suci Nyepi · Saka 1949', kind: 'national' },
  { month: 3, day: 9, label: 'Cuti bersama Idulfitri', kind: 'leave' },
  { month: 3, day: 10, label: 'Idulfitri 1448 H', kind: 'national' },
  { month: 3, day: 11, label: 'Idulfitri 1448 H', kind: 'national' },
  { month: 3, day: 12, label: 'Cuti bersama Idulfitri', kind: 'leave' },
  { month: 3, day: 15, label: 'Cuti bersama Idulfitri', kind: 'leave' },
  { month: 3, day: 25, label: 'Cuti bersama Wafat Yesus Kristus', kind: 'leave' },
  { month: 3, day: 26, label: 'Wafat Yesus Kristus', kind: 'national' },
  { month: 3, day: 28, label: 'Kebangkitan Yesus Kristus (Paskah)', kind: 'national' },
  { month: 5, day: 1, label: 'Hari Buruh Internasional', kind: 'national' },
  { month: 5, day: 6, label: 'Kenaikan Yesus Kristus', kind: 'national' },
  { month: 5, day: 17, label: 'Iduladha 1448 H', kind: 'national' },
  { month: 5, day: 18, label: 'Cuti bersama Iduladha', kind: 'leave' },
  { month: 5, day: 19, label: 'Cuti bersama Waisak', kind: 'leave' },
  { month: 5, day: 20, label: 'Hari Raya Waisak 2571 BE', kind: 'national' },
  { month: 6, day: 1, label: 'Hari Lahir Pancasila', kind: 'national' },
  { month: 6, day: 6, label: 'Tahun Baru Islam 1449 H', kind: 'national' },
  { month: 8, day: 15, label: 'Maulid Nabi Muhammad SAW', kind: 'national' },
  { month: 8, day: 17, label: 'Proklamasi Kemerdekaan RI', kind: 'national' },
  { month: 12, day: 24, label: 'Cuti bersama Kelahiran Yesus Kristus', kind: 'leave' },
  { month: 12, day: 25, label: 'Kelahiran Yesus Kristus', kind: 'national' },
  { month: 12, day: 26, label: 'Isra Mikraj Nabi Muhammad SAW', kind: 'national' },
];
export function calendarDays(month: number) {
  const offset = new Date(Date.UTC(CALENDAR_YEAR, month - 1, 1)).getUTCDay();
  const count = new Date(Date.UTC(CALENDAR_YEAR, month, 0)).getUTCDate();
  return Array.from({ length: 42 }, (_, i) => i >= offset && i < offset + count ? i - offset + 1 : null);
}
export function calendarSlideMonth(slide: number) { return slide >= 66 && slide <= 77 ? slide - 65 : null; }

/** Zodiac shown on each month slide: the sign that covers most of that month. */
export const CALENDAR_ZODIAC = [
  { name: 'Capricorn', symbol: '♑', range: '22 Des – 19 Jan' },
  { name: 'Aquarius', symbol: '♒', range: '20 Jan – 18 Feb' },
  { name: 'Pisces', symbol: '♓', range: '19 Feb – 20 Mar' },
  { name: 'Aries', symbol: '♈', range: '21 Mar – 19 Apr' },
  { name: 'Taurus', symbol: '♉', range: '20 Apr – 20 Mei' },
  { name: 'Gemini', symbol: '♊', range: '21 Mei – 20 Jun' },
  { name: 'Cancer', symbol: '♋', range: '21 Jun – 22 Jul' },
  { name: 'Leo', symbol: '♌', range: '23 Jul – 22 Agu' },
  { name: 'Virgo', symbol: '♍', range: '23 Agu – 22 Sep' },
  { name: 'Libra', symbol: '♎', range: '23 Sep – 22 Okt' },
  { name: 'Scorpio', symbol: '♏', range: '23 Okt – 21 Nov' },
  { name: 'Sagittarius', symbol: '♐', range: '22 Nov – 21 Des' },
] as const;

/** Extra footnotes per month, shown under the holiday list. */
export const CALENDAR_EXTRA_NOTES: Partial<Record<number, string>> = {
  12: '*Libur Sekolah Semester Ganjil Desember–Januari 2027/2028',
};

/** Services listed on nempogarut.com, shown on the closing contact slide. */
export const NEMPO_SERVICES = [
  { name: 'Event Organizer', desc: 'Acara rapi dari konsep sampai pelaksanaan' },
  { name: 'Wedding Organizer', desc: 'Hari bahagia dengan tim yang jaga detail' },
  { name: 'Tour & Travel', desc: 'Perjalanan rombongan & gathering' },
  { name: 'Sosmed Management', desc: 'Strategi konten biar brand konsisten' },
  { name: 'Wedding Invitation', desc: 'Undangan digital yang personal' },
  { name: 'Web Development', desc: 'Website responsif untuk bisnis' },
  { name: 'Design Creative', desc: 'Visual kreatif sesuai karakter brand' },
  { name: 'Talent Management', desc: 'Kembangkan talenta lokal Garut' },
  { name: 'Business System', desc: 'Sistem digital operasional bisnis' },
  { name: 'Momen Digital', desc: 'Year book & kenangan digital' },
] as const;
