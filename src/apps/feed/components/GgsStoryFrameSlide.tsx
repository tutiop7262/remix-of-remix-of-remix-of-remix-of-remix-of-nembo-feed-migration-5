import type { Ref } from 'react';
import { Instagram, Phone } from 'lucide-react';
import logo from '@/assets/ggs-beauty-logo-card.png';
import background from '@/assets/ggs-story-13-salon-pink-hairdryer-up.png.asset.json';
import creambathPhoto from '@/assets/ggs-story-13-creambath-team-original.png.asset.json';
import nailArtPhoto from '@/assets/ggs-story-14-nail-art-oranye-hitam.png.asset.json';
import { GGS_STORY_CREAMBATH, formatCreambathPrice } from './ggs-story-creambath';
import massagePhoto from '@/assets/ggs-story-14-massage-punggung-bagus.jpg.asset.json';
import nailArtArchPhoto from '@/assets/ggs-story-15-nail-art-pink-pita.jpg.asset.json';
import massageHairPhoto from '@/assets/ggs-story-16-massage-asli.jpg.asset.json';
import braidBackground from '@/assets/ggs-story-16-latar-kepang-tajam.webp.asset.json';
import massageTitleArt from '@/assets/ggs-story-16-judul-massage-bunga.webp.asset.json';
import nailArtTitleArt from '@/assets/ggs-story-17-judul-nail-art-bunga.webp.asset.json';
import { GGS_STORY_MASSAGE_PROMO } from './ggs-story-massage-promo';
import { GGS_STORY_NAIL_ART_PROMO } from './ggs-story-nail-art-promo';
import './GgsStoryFrameSlide.css';

const OFFERS = {
  creambath: {
    label: 'GGS Story frame identitas GGS Beauty',
    photo: creambathPhoto.url,
    photoAlt: 'Foto asli tim GGS Beauty di salon',
    photoPosition: 'center',
    service: GGS_STORY_CREAMBATH.service,
    priceLabel: 'Mulai',
    price: GGS_STORY_CREAMBATH.startingPrice,
    unit: '',
    note: '',
    frame: 'box',
    titleOnly: false,
    showContact: true,
    titleArt: '',
    titleArtClass: '',
  },
  nailArt: {
    label: 'GGS Story promo Nail Art GGS Beauty',
    photo: nailArtPhoto.url,
    photoAlt: 'Foto asli pelanggan memamerkan nail art oranye dan hitam',
    photoPosition: '50% 32%',
    service: GGS_STORY_NAIL_ART_PROMO.service,
    priceLabel: 'Mulai',
    price: GGS_STORY_NAIL_ART_PROMO.startingPrice,
    unit: '',
    note: '',
    frame: 'box',
    titleOnly: false,
    showContact: true,
    titleArt: '',
    titleArtClass: '',
  },
  massage: {
    label: 'GGS Story promo Massage GGS Beauty',
    photo: massagePhoto.url,
    photoAlt: 'Foto pijat punggung dan bahu di GGS Beauty (kualitas diperbagus)',
    photoPosition: '50% 75%',
    service: GGS_STORY_MASSAGE_PROMO.service,
    priceLabel: 'Hanya',
    price: GGS_STORY_MASSAGE_PROMO.hourlyPrice,
    unit: GGS_STORY_MASSAGE_PROMO.unit,
    note: GGS_STORY_MASSAGE_PROMO.audienceNote,
    frame: 'box',
    titleOnly: false,
    showContact: true,
    titleArt: '',
    titleArtClass: '',
  },
  nailArtArch: {
    label: 'GGS Story Nail Art GGS Beauty',
    photo: nailArtArchPhoto.url,
    photoAlt: 'Foto tangan pelanggan dengan nail art pink berpita perak (kulit dicerahkan)',
    photoPosition: '50% 64%',
    service: GGS_STORY_NAIL_ART_PROMO.service,
    priceLabel: '',
    price: 0,
    unit: '',
    note: '',
    frame: 'arch',
    titleOnly: true,
    showContact: false,
    titleArt: '',
    titleArtClass: '',
  },
  massageHair: {
    label: 'GGS Story Massage GGS Beauty',
    photo: massageHairPhoto.url,
    photoAlt: 'Foto pijat punggung dan bahu di GGS Beauty',
    photoPosition: '50% 80%',
    service: GGS_STORY_MASSAGE_PROMO.service,
    priceLabel: '',
    price: 0,
    unit: '',
    note: '',
    frame: 'hair',
    titleOnly: true,
    showContact: false,
    titleArt: massageTitleArt.url,
    titleArtClass: '',
  },
  nailArtHair: {
    label: 'GGS Story Nail Art GGS Beauty (bingkai kepang)',
    photo: nailArtArchPhoto.url,
    photoAlt: 'Foto tangan pelanggan dengan nail art pink berpita perak (kulit dicerahkan)',
    photoPosition: '50% 52%',
    service: GGS_STORY_NAIL_ART_PROMO.service,
    priceLabel: '',
    price: 0,
    unit: '',
    note: '',
    frame: 'hair',
    titleOnly: true,
    showContact: false,
    titleArt: nailArtTitleArt.url,
    titleArtClass: ' ggsf-title-art--nail',
  },
} as const;

export function GgsStoryFrameSlide({ exportRef, plain = false, offer = 'creambath' }: { exportRef?: Ref<HTMLElement>; plain?: boolean; offer?: keyof typeof OFFERS }) {
  const data = OFFERS[offer];
  return (
    <section ref={exportRef} className={`ggsf-root${plain ? ' ggsf-root--plain' : ''}${data.frame === 'arch' ? ' ggsf-root--arch' : data.frame === 'hair' ? ' ggsf-root--hair' : ''}`} aria-label={data.label}>
      <img className="ggsf-bg" src={data.frame === 'hair' ? braidBackground.url : background.url} alt="" />
      <img className="ggsf-logo" src={logo} alt="GGS Beauty" />
      <div className="ggsf-hole"><img src={data.photo} alt={data.photoAlt} style={{ objectPosition: data.photoPosition }} /></div>
      {data.frame === 'hair' ? null : <div className="ggsf-window" aria-hidden="true" />}
      {data.note ? <p className="ggsf-note">{data.note}</p> : null}
      {data.titleOnly ? (
        data.titleArt ? (
          <div className="ggsf-caption ggsf-caption--title ggsf-caption--art"><img className={`ggsf-title-art${data.titleArtClass}`} src={data.titleArt} alt="" /><h3>{data.service}</h3></div>
        ) : (
          <div className="ggsf-caption ggsf-caption--title"><h3>{data.service}</h3></div>
        )
      ) : (
        <div className="ggsf-caption">
          <div><small>Promo</small><h3>{data.service}</h3></div>
          <p><small>{data.priceLabel}</small><strong>{formatCreambathPrice(data.price)}{data.unit ? <span>{data.unit}</span> : null}</strong></p>
        </div>
      )}
      {data.showContact ? (
      <p className="ggsf-contact">
        <span><Instagram aria-hidden="true" />@ggsbeauty.hair.co</span>
        <span><Phone aria-hidden="true" />0823-4277-7723</span>
      </p>
      ) : null}
    </section>
  );
}
