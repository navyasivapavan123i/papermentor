'use client'

import { useState } from 'react'

export function UploadCard() {
  const [loading, setLoading] = useState(false)

  return (
    <div className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-lg font-semibold">Upload research paper</h2>
      <p className="mt-2 text-sm text-slate-400">Drag and drop PDF to start analysis.</p>
      <button
        className="mt-4 rounded-xl bg-indigo-500 px-4 py-2 text-sm font-medium hover:bg-indigo-400"
        onClick={() => setLoading((v) => !v)}
      >
        {loading ? 'Analyzing...' : 'Upload PDF'}
      </button>
    </div>
  )
}
