import { createFileRoute } from '@tanstack/react-router';
import { Download } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';

const V = 25;
const DOCS = [
  { slug: 'kosong', nama: 'Kosong', pdf: '/downloads/mou-ggs-a4.pdf', img: '/mou-ggs', file: 'MOU-GGS-A4.pdf' },
  ...([['deni', 'Deni Anugrah Hidayat'], ['piping', 'Piping Handiana'], ['sipa', 'Sipa Nurpitri'], ['siti', 'Siti Fitriyah'], ['rezha', 'Rezha L. Safitrie'], ['anggi', 'Anggi Aviyani'], ['ismayanti', 'Ismayanti']] as [string, string][])
    .map(([slug, nama]) => ({ slug, nama, pdf: `/downloads/mou-ggs-${slug}-a4.pdf`, img: `/mou-ggs/${slug}`, file: `MOU-GGS-${nama.replace(/[^A-Za-z]+/g, '-')}.pdf` })),
];

export const Route = createFileRoute('/mou-ggs')({
  head: () => ({ meta: [
    { title: 'MOU GGS Beauty — Perjanjian Kerja A4' },
    { name: 'description', content: 'Dokumen perjanjian kerja GGS Ganteng Geulis Studio, empat halaman A4 dengan tab dan PDF per karyawan.' },
    { property: 'og:title', content: 'MOU GGS Beauty — Perjanjian Kerja A4' },
    { property: 'og:description', content: 'Pratinjau dan unduh perjanjian kerja GGS Beauty dalam PDF A4.' },
    { property: 'og:type', content: 'website' },
    { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: MouPage,
});

function MouPage() {
  return (
    <main className="min-h-screen bg-background px-3 py-5 text-foreground sm:px-6" aria-label="Dokumen MOU GGS">
      <header className="mx-auto mb-4 max-w-3xl border-b border-border pb-4">
        <h1 className="font-serif text-2xl font-bold">MOU GGS Beauty</h1><p className="mt-1 text-sm text-muted-foreground">Perjanjian kerja · A4 · 4 halaman · satu tab per karyawan</p>
      </header>
      <Tabs defaultValue="kosong" className="mx-auto max-w-3xl">
        <TabsList className="mb-4 flex h-auto flex-wrap justify-start">
          {DOCS.map(d => <TabsTrigger key={d.slug} value={d.slug}>{d.nama}</TabsTrigger>)}
        </TabsList>
        {DOCS.map(d => (
          <TabsContent key={d.slug} value={d.slug} className="flex flex-col gap-8">
            <Button asChild className="self-end"><a href={`${d.pdf}?v=${V}`} download={d.file}><Download className="size-4" />Unduh PDF A4 — {d.nama}</a></Button>
            {[1, 2, 3, 4].map(page => (
              <figure key={page} className="m-0">
                <figcaption className="mb-2 text-sm text-muted-foreground">Halaman {page} dari 4</figcaption>
                <img src={`${d.img}/page-${page}.png?v=${V}`} alt={`MOU GGS ${d.nama} halaman ${page}`} width="1985" height="2807" loading="lazy" className="block h-auto w-full border border-border" />
              </figure>
            ))}
          </TabsContent>
        ))}
      </Tabs>
    </main>
  );
}
