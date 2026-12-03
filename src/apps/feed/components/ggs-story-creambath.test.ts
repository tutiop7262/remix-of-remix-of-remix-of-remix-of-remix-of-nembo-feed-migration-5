import { describe, expect, it } from 'vitest';
import { GGS_STORY_CREAMBATH } from './ggs-story-creambath';

describe('GGS Story Creambath offer', () => {
  it('starts at IDR 80,000 rather than a fixed price', () => {
    expect(GGS_STORY_CREAMBATH.startingPrice).toBe(80000);
    expect(GGS_STORY_CREAMBATH.currency).toBe('IDR');
    expect(GGS_STORY_CREAMBATH.priceKind).toBe('starting');
  });
});