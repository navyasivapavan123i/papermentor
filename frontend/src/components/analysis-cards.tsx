import type { AnalysisOutput } from "@/types/paper";

const cardCls = "rounded-2xl border border-slate-800 bg-slate-900/70 p-5";

export function AnalysisCards({ analysis, loading }: { analysis: AnalysisOutput | null; loading: boolean }) {
  if (loading) return <div className={cardCls}>Generating structured analysis...</div>;
  if (!analysis) return <div className={cardCls}>Upload a paper to see summary, contributions, methodology, quiz, and flashcards.</div>;

  return (
    <section className="grid gap-4 sm:grid-cols-2">
      <article className={cardCls}><h3 className="font-medium text-violet-300">Summary</h3><p className="mt-2 text-sm text-slate-300">{analysis.summary}</p></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Contributions</h3><ul className="mt-2 list-disc space-y-1 pl-5 text-sm text-slate-300">{analysis.contributions.map((c, i) => <li key={i}>{c}</li>)}</ul></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Methodology</h3><p className="mt-2 text-sm text-slate-300">{analysis.methodology}</p></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Terminology</h3><ul className="mt-2 space-y-2 text-sm text-slate-300">{analysis.terminology.slice(0,4).map((t, i) => <li key={i}><span className="font-semibold">{t.term || "Term"}:</span> {t.definition || "Not specified in the paper."}</li>)}</ul></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Quiz</h3><ul className="mt-2 list-decimal space-y-1 pl-5 text-sm text-slate-300">{analysis.quiz.slice(0,4).map((q, i) => <li key={i}>{q.question || "Not specified in the paper."}</li>)}</ul></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Flashcards</h3><ul className="mt-2 space-y-2 text-sm text-slate-300">{analysis.flashcards.slice(0,4).map((f, i) => <li key={i}><span className="font-semibold">Q:</span> {f.question} <br/><span className="font-semibold">A:</span> {f.answer}</li>)}</ul></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Future Work</h3><p className="mt-2 text-sm text-slate-300">Authors: {analysis.future_work.author_stated?.join(", ") || "Not specified in the paper."}</p><p className="mt-1 text-sm text-slate-300">AI suggestions: {analysis.future_work.ai_suggested?.join(", ") || "Not specified in the paper."}</p></article>
      <article className={cardCls}><h3 className="font-medium text-violet-300">Roadmap</h3><ol className="mt-2 list-decimal space-y-1 pl-5 text-sm text-slate-300">{analysis.roadmap.map((r, i) => <li key={i}>{r}</li>)}</ol></article>
    </section>
  );
}
