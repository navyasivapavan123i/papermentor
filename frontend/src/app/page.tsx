"use client";

import { motion } from "framer-motion";
import { BookOpen, Brain, Sparkles } from "lucide-react";
import { Dashboard } from "@/components/dashboard";

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-slate-950 via-slate-900 to-slate-950 px-6 py-10">
      <section className="mx-auto max-w-6xl">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-10 rounded-3xl border border-slate-800 bg-slate-900/70 p-8 backdrop-blur"
        >
          <div className="flex flex-wrap items-center gap-3 text-violet-300">
            <Sparkles className="h-5 w-5" />
            <p className="text-sm uppercase tracking-[0.3em]">PaperMentor AI Agent</p>
          </div>
          <h1 className="mt-4 text-4xl font-semibold leading-tight text-white md:text-5xl">Learn research papers faster.</h1>
          <p className="mt-4 max-w-3xl text-slate-300">
            Upload papers, get structured explanations, quiz yourself, and ask follow-up questions grounded in retrieved context.
          </p>
          <div className="mt-6 flex gap-4 text-slate-300">
            <div className="flex items-center gap-2"><BookOpen className="h-4 w-4" /> Structured report</div>
            <div className="flex items-center gap-2"><Brain className="h-4 w-4" /> RAG grounded chat</div>
          </div>
        </motion.div>
        <Dashboard />
      </section>
    </main>
  );
}
