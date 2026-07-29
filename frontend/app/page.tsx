import { AnalysisGrid } from '../components/analysis-grid'
import { UploadCard } from '../components/upload-card'

export default function HomePage() {
  return (
    <main className="mx-auto max-w-6xl space-y-6 p-6">
      <header className="space-y-2">
        <h1 className="text-3xl font-bold">PaperMentor</h1>
        <p className="text-slate-400">AI-powered research paper explainer agent</p>
      </header>
      <UploadCard />
      <AnalysisGrid />
    </main>
  )
}
