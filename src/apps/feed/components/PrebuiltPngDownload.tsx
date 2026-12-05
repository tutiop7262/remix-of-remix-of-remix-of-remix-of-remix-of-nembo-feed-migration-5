import { useEffect, useState, type MouseEvent } from 'react';
import { createPortal } from 'react-dom';
import { Download, X } from 'lucide-react';

function isTouchDevice() {
  return (
    /iPad|iPhone|iPod|Android/.test(navigator.userAgent) ||
    (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1) ||
    window.matchMedia('(pointer: coarse)').matches
  );
}

/**
 * Download button for a prebuilt PNG. The file is fetched into memory as soon
 * as the slide is shown. On computers a tap saves it through a same-origin
 * blob link; on phones and tablets it opens the share sheet ("Simpan Gambar" /
 * "Simpan ke File"). When sharing is unavailable or refused (as inside an
 * embedded preview), it shows the picture full-screen in the page so it can be
 * saved with a long press — that needs no popup, share or download permission.
 */
export function PrebuiltPngDownload({
  src,
  fileName,
  label,
  className,
  mimeType = 'image/png',
}: {
  src: string;
  fileName: string;
  label: string;
  className?: string;
  /** File type of the prebuilt image; PNG unless the file is a JPG. */
  mimeType?: string;
}) {
  const [blob, setBlob] = useState<Blob | null>(null);
  const [blobUrl, setBlobUrl] = useState<string | null>(null);
  const [showSaver, setShowSaver] = useState(false);

  useEffect(() => {
    let cancelled = false;
    let url: string | null = null;
    fetch(src)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.blob();
      })
      .then((data) => {
        if (cancelled) return;
        const png = new Blob([data], { type: mimeType });
        url = URL.createObjectURL(png);
        setBlob(png);
        setBlobUrl(url);
      })
      .catch(() => {
        /* fall back to the direct file link */
      });
    return () => {
      cancelled = true;
      if (url) window.setTimeout(() => URL.revokeObjectURL(url!), 30_000);
    };
  }, [src, mimeType]);

  const handleClick = (event: MouseEvent<HTMLAnchorElement>) => {
    if (!isTouchDevice()) return; // normal download on computers
    event.preventDefault();
    const openInTab = () => setShowSaver(true);
    if (blob) {
      const file = new File([blob], fileName, { type: mimeType });
      if (navigator.canShare?.({ files: [file] })) {
        navigator.share({ files: [file], title: fileName }).catch((error: DOMException) => {
          if (error?.name !== 'AbortError') openInTab();
        });
        return;
      }
    }
    openInTab();
  };

  return (
    <>
    <a
      href={blobUrl ?? src}
      download={fileName}
      onClick={handleClick}
      className={className}
      data-ready={blobUrl ? 'true' : 'false'}
    >
      <Download className="h-3.5 w-3.5" aria-hidden="true" />
      {label}
    </a>
    {showSaver &&
      createPortal(
        <div
          role="dialog"
          aria-modal="true"
          aria-label="Simpan gambar"
          className="fixed inset-0 z-[1000] flex flex-col items-center gap-3 overflow-auto bg-foreground/90 p-4 text-background"
        >
          <div className="flex w-full max-w-md items-center justify-between gap-3">
            <p className="min-w-0 text-sm font-semibold">
              Tekan lama gambar, lalu pilih “Simpan ke Foto” / “Download gambar”.
            </p>
            <button
              type="button"
              onClick={() => setShowSaver(false)}
              className="inline-flex shrink-0 items-center gap-1 rounded-full bg-background px-3 py-2 text-sm font-semibold text-foreground"
            >
              <X className="h-4 w-4" aria-hidden="true" />
              Tutup
            </button>
          </div>
          <img
            src={src}
            alt={fileName}
            className="block h-auto w-full max-w-md rounded-lg"
            style={{ WebkitTouchCallout: 'default', userSelect: 'auto' }}
          />
        </div>,
        document.body,
      )}
    </>
  );
}
