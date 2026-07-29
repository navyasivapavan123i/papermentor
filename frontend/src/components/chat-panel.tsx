"use client";

import { useState } from "react";
import { useChat } from "@/hooks/use-papermentor";

export function ChatPanel({ paperId }: { paperId: number | null }) {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<Array<{ role: string; content: string }>>([]);
  const chat = useChat();

  const submit = async () => {
    if (!paperId || !question.trim()) return;
    setMessages((m) => [...m, { role: "user", content: question }]);
    const answer = await chat.mutateAsync({ paperId, question });
    setMessages((m) => [...m, { role: "assistant", content: answer }]);
    setQuestion("");
  };

  return (
    <section className="rounded-3xl border border-slate-800 bg-slate-900/70 p-6">
      <h2 className="text-xl font-semibold text-white">Follow-up Q&A</h2>
      <div className="mt-4 max-h-64 space-y-3 overflow-auto rounded-2xl bg-slate-950/60 p-3">
        {messages.length === 0 && <p className="text-sm text-slate-500">Ask questions like “Explain Equation 3”.</p>}
        {messages.map((m, i) => (
          <div key={i} className={m.role === "user" ? "text-violet-200" : "text-slate-200"}>
            <span className="mr-2 text-xs uppercase text-slate-500">{m.role}</span>{m.content}
          </div>
        ))}
      </div>
      <div className="mt-4 flex gap-2">
        <input
          className="flex-1 rounded-xl border border-slate-700 bg-slate-950 px-3 py-2 text-sm outline-none ring-violet-400 focus:ring"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Summarize section 4"
        />
        <button onClick={submit} disabled={chat.isPending || !paperId} className="rounded-xl bg-violet-500 px-4 py-2 text-sm font-medium text-white disabled:opacity-40">
          Ask
        </button>
      </div>
    </section>
  );
}
