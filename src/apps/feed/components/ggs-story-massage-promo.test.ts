import { describe, expect, it } from 'vitest';
import { formatCreambathPrice } from './ggs-story-creambath';
import { GGS_STORY_MASSAGE_PROMO } from './ggs-story-massage-promo';

describe('GGS Story Massage offer', () => {
  it('costs IDR 85,000 per hour', () => {
    expect(GGS_STORY_MASSAGE_PROMO.hourlyPrice).toBe(85000);
    expect(GGS_STORY_MASSAGE_PROMO.currency).toBe('IDR');
    expect(GGS_STORY_MASSAGE_PROMO.priceKind).toBe('hourly');
    expect(GGS_STORY_MASSAGE_PROMO.unit).toBe('/jam');
    expect(formatCreambathPrice(GGS_STORY_MASSAGE_PROMO.hourlyPrice)).toBe('Rp85.000');
  });

  it('tells men they are welcome too', () => {
    expect(GGS_STORY_MASSAGE_PROMO.audienceNote).toBe('Cowok juga bisa!');
  });
});
