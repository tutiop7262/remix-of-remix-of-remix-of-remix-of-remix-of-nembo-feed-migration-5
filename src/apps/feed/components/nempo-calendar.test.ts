import { describe, expect, it } from 'vitest';
import { CALENDAR_HOLIDAYS, CALENDAR_SLIDES, calendarDays, calendarSlideMonth } from './nempo-calendar';

describe('NEMPO calendar 2027', () => {
  it('starts the cover at slide 65 and ends December at 77', () => {
    expect(CALENDAR_SLIDES).toEqual([65,66,67,68,69,70,71,72,73,74,75,76,77,78]);
    expect(calendarSlideMonth(65)).toBeNull();
    expect(calendarSlideMonth(66)).toBe(1);
    expect(calendarSlideMonth(77)).toBe(12);
    expect(calendarSlideMonth(78)).toBeNull();
  });
  it('places January 1 2027 on Friday and includes all 31 days', () => {
    const days = calendarDays(1);
    expect(days[5]).toBe(1);
    expect(days.filter(d => d !== null)).toHaveLength(31);
  });
  it('has 28 days in February 2027, not a leap year', () => {
    expect(calendarDays(2).filter(d => d !== null)).toHaveLength(28);
    expect(calendarDays(2)).not.toContain(29);
  });
  it('uses exactly the 18 national holiday dates in the official SKB', () => {
    expect(CALENDAR_HOLIDAYS.filter(h => h.kind === 'national').map(h => `${h.month}-${h.day}`)).toEqual(['1-1','1-5','2-6','3-8','3-10','3-11','3-26','3-28','5-1','5-6','5-17','5-20','6-1','6-6','8-15','8-17','12-25','12-26']);
  });
  it('uses exactly the eight shared leave dates in the official SKB', () => {
    expect(CALENDAR_HOLIDAYS.filter(h => h.kind === 'leave').map(h => `${h.month}-${h.day}`)).toEqual(['2-5','3-9','3-12','3-15','3-25','5-18','5-19','12-24']);
  });
});