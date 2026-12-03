import { describe, expect, it } from 'vitest';
import { CALENDAR_CONTACT_SLIDE } from './nempo-calendar';
import { NEMPO_TAHUN_BARU_SLIDE, NTB_EXPORT, nempoTahunBaru } from './nempo-tahun-baru';

describe('NEMPO "Tahun Baruan" slide', () => {
  it('is the NEMPO Feed slide right after the calendar series', () => {
    expect(NEMPO_TAHUN_BARU_SLIDE).toBe(CALENDAR_CONTACT_SLIDE + 1);
  });
  it("is dated on New Year's Eve: Kamis, 31 Desember 2026, welcoming 2027", () => {
    const { date, newYear } = nempoTahunBaru;
    expect([date.weekday, date.day, date.month, date.year]).toEqual(['Kamis', '31', 'Desember', '2026']);
    expect(Number(newYear)).toBe(Number(date.year) + 1);
  });
  it('asks the audience and offers four numbered answers to pick in the comments', () => {
    expect(nempoTahunBaru.headline.accent.endsWith('?')).toBe(true);
    expect(nempoTahunBaru.options).toHaveLength(4);
  });
  it('downloads as a 3:4 feed PNG at 3× (3240×4320)', () => {
    expect(NTB_EXPORT).toEqual({ width: 3240, height: 4320 });
  });
});
