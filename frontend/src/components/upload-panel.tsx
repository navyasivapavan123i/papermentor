"use client";

import { useRef, useState } from "react";
import { UploadCloud } from "lucide-react";

export function UploadPanel({ onUpload, loading }: { onUpload: (file: File) => Promise<void>; loading: boolean }) {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [progress, setProgress] = useState(0);

  const handleFile = async (file: File) => {
    setProgress(10);
    await onUpload(file);
    setProgress(100);
    setTimeout(() => setProgress(0), 1500);
  };

  return (
    <section className="rounded-3xl border border-slate-800 bg-slate-900/70 p-6">
      <h2 className="text-xl font-semibold text-white">Upload a research paper</h2>
      <p className="mt-2 text-sm text-slate-400">Drag-and-drop or choose a PDF file.</p>

      <button
        className="mt-6 flex w-full items-center justify-center gap-2 rounded-2xl border border-dashed border-violet-400/50 bg-violet-500/10 p-10 text-violet-200 transition hover:bg-violet-500/20"
        onClick={() => inputRef.current?.click()}
        disabled={loading}
      >
        <UploadCloud className="h-6 w-6" />
        {loading ? "Analyzing paper..." : "Select PDF"}
      </button>
      <input
        ref={inputRef}
        type="file"
        accept="application/pdf"
        className="hidden"
        onChange={(e) => e.target.files?.[0] && handleFile(e.target.files[0])}
      />

      <div className="mt-4 h-2 w-full overflow-hidden rounded-full bg-slate-800">
        <div className="h-full rounded-full bg-violet-400 transition-all" style={{ width: `${progress}%` }} />
      </div>
    </section>
  );
}
