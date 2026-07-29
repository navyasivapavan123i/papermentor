"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import { UploadPanel } from "@/components/upload-panel";
import { AnalysisCards } from "@/components/analysis-cards";
import { ChatPanel } from "@/components/chat-panel";
import { useAnalyzePaper, useUploadPaper } from "@/hooks/use-papermentor";
import type { AnalysisOutput } from "@/types/paper";

export function Dashboard() {
  const [paperId, setPaperId] = useState<number | null>(null);
  const [analysis, setAnalysis] = useState<AnalysisOutput | null>(null);
  const upload = useUploadPaper();
  const analyze = useAnalyzePaper();

  const onUpload = async (file: File) => {
    const result = await upload.mutateAsync(file);
    setPaperId(result.id);
    const analysisResult = await analyze.mutateAsync(result.id);
    setAnalysis(analysisResult);
  };

  return (
    <div className="grid gap-6 lg:grid-cols-[1fr_1.2fr]">
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="space-y-6">
        <UploadPanel onUpload={onUpload} loading={upload.isPending || analyze.isPending} />
        <ChatPanel paperId={paperId} />
      </motion.div>
      <AnalysisCards analysis={analysis} loading={analyze.isPending} />
    </div>
  );
}
