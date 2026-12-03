import { describe, expect, it } from 'vitest';
import { formatCreambathPrice } from './ggs-story-creambath';
import { GGS_STORY_NAIL_ART_PROMO } from './ggs-story-nail-art-promo';

describe('GGS Story Nail Art offer', () => {
  it('starts at IDR 35,000 rather than a fixed price', () => {
    expect(GGS_STORY_NAIL_ART_PROMO.startingPrice).toBe(35000);
    expect(GGS_STORY_NAIL_ART_PROMO.currency).toBe('IDR');
    expect(GGS_STORY_NAIL_ART_PROMO.priceKind).toBe('starting');
    expect(formatCreambathPrice(GGS_STORY_NAIL_ART_PROMO.startingPrice)).toBe('Rp35.000');
  });
});
