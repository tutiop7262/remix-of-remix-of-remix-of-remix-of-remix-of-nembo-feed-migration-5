import { createFileRoute } from '@tanstack/react-router';
import { Download } from 'lucide-react';
import { Button } from '@/components/ui/button';

const PAGES = [1, 2, 3, 4, 5];

export const Route = createFileRoute('/sop-ggs')({
  head: () => ({ meta: [
    { title: 'SOP, Visi, Misi & Budaya Kerja GGS — A4 siap cetak' },
    { name: 'description', content: 'SOP barbershop & salon serta visi, misi dan budaya kerja GGS Ganteng Geulis Studio, siap cetak A4.' },
    { property: 'og:title', content: 'SOP, Visi, Misi & Budaya Kerja GGS' },
    { property: 'og:description', content: 'Pratinjau dan unduh SOP GGS dalam PDF A4.' },
    { property: 'og:type', content: 'website' },
    { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: SopPage,
});

function SopPage() {
  return (
    <main className="min-h-screen bg-background px-3 py-5 text-foreground sm:px-6" aria-label="SOP GGS">
      <header className="mx-auto mb-5 flex max-w-3xl flex-wrap items-center justify-between gap-4 border-b border-border pb-4">
        <div><h1 className="font-serif text-2xl font-bold">SOP, Visi, Misi & Budaya Kerja GGS</h1><p className="mt-1 text-sm text-muted-foreground">Pedoman tim · A4 · {PAGES.length} halaman</p></div>
        <Button asChild><a href="/downloads/sop-ggs-a4.pdf?v=10" download="SOP-GGS-A4.pdf"><Download className="size-4" />Unduh PDF A4</a></Button>
      </header>
      <div className="mx-auto flex max-w-3xl flex-col gap-4">
        {PAGES.map((n) => (
          <img key={n} src={`/sop-ggs/page-${n}.png?v=10`} alt={`SOP GGS halaman ${n}`} width="1985" height="2807" loading={n === 1 ? 'eager' : 'lazy'} className="block h-auto w-full border border-border" />
        ))}
      </div>
    </main>
  );
}
