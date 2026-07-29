const cards = ['Summary', 'Contributions', 'Methodology', 'Terminology', 'Quiz', 'Flashcards', 'Future Work', 'Roadmap']

export function AnalysisGrid() {
  return (
    <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
      {cards.map((card) => (
        <div key={card} className="rounded-2xl border border-slate-800 bg-slate-900 p-4">
          <h3 className="text-sm font-semibold text-slate-200">{card}</h3>
          <p className="mt-2 text-xs text-slate-400">Generated output appears here.</p>
        </div>
      ))}
    </div>
  )
}
