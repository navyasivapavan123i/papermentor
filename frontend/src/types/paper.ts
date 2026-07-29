export interface AnalysisOutput {
  summary: string;
  one_line_summary: string;
  problem: string;
  motivation: string;
  contributions: string[];
  methodology: string;
  terminology: Array<Record<string, string>>;
  prerequisites: string[];
  experiments: string;
  results: string;
  strengths: string[];
  limitations: { author_stated: string[]; ai_inferred: string[] };
  future_work: { author_stated: string[]; ai_suggested: string[] };
  applications: string[];
  takeaways: string[];
  difficulty: Record<string, string | number>;
  roadmap: string[];
  quiz: Array<Record<string, string>>;
  flashcards: Array<Record<string, string>>;
}
