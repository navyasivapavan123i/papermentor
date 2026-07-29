"use client";

import { useMutation } from "@tanstack/react-query";
import { apiClient } from "@/services/api-client";
import type { AnalysisOutput } from "@/types/paper";

export function useUploadPaper() {
  return useMutation({
    mutationFn: (file: File) => apiClient.upload(file),
  });
}

export function useAnalyzePaper() {
  return useMutation<AnalysisOutput, Error, number>({
    mutationFn: (paperId) => apiClient.analyze(paperId),
  });
}

export function useChat() {
  return useMutation<string, Error, { paperId: number; question: string }>({
    mutationFn: ({ paperId, question }) => apiClient.chat(paperId, question),
  });
}
