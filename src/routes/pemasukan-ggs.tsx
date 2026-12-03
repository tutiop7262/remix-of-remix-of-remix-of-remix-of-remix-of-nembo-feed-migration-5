import { createFileRoute } from '@tanstack/react-router';
import { Download } from 'lucide-react';
import { Button } from '@/components/ui/button';

export const Route = createFileRoute('/pemasukan-ggs')({
  head: () => ({ meta: [
    { title: 'Daftar Pemasukan GGS — A4 siap cetak' },
    { name: 'description', content: 'Daftar pemasukan harian GGS Ganteng Geulis Studio: pelanggan, nomor WA, layanan, karyawan, harga, diskon, metode bayar, jumlah dan keterangan, siap cetak A4 landscape.' },
    { property: 'og:title', content: 'Daftar Pemasukan GGS — A4 siap cetak' },
    { property: 'og:description', content: 'Pratinjau dan unduh daftar pemasukan GGS dalam PDF A4.' },
    { property: 'og:type', content: 'website' },
    { name: 'twitter:card', content: 'summary_large_image' },
  ] }),
  component: PemasukanPage,
});

function PemasukanPage() {
  return (
    <main className="min-h-screen bg-background px-3 py-5 text-foreground sm:px-6" aria-label="Daftar pemasukan GGS">
      <header className="mx-auto mb-5 flex max-w-5xl flex-wrap items-center justify-between gap-4 border-b border-border pb-4">
        <div><h1 className="font-serif text-2xl font-bold">Daftar Pemasukan GGS</h1><p className="mt-1 text-sm text-muted-foreground">Pendapatan harian · A4 landscape · 1 halaman</p></div>
        <Button asChild><a href="/downloads/pemasukan-ggs-a4.pdf?v=15" download="Daftar-Pemasukan-GGS-A4-Landscape.pdf"><Download className="size-4" />Unduh PDF A4</a></Button>
      </header>
      <div className="mx-auto max-w-5xl">
        <img src="/pemasukan-ggs/page-1.png?v=15" alt="Daftar pemasukan GGS" width="2807" height="1985" fetchPriority="high" className="block h-auto w-full border border-border" />
      </div>
    </main>
  );
}
