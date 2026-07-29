import type { AnalysisOutput } from "@/types/paper";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api";
const TOKEN_KEY = "papermentor_token";

function token() {
  if (typeof window === "undefined") return "";
  return localStorage.getItem(TOKEN_KEY) ?? "";
}

async function authToken() {
  if (token()) return token();
  const email = `demo_${Date.now()}@papermentor.app`;
  const password = "password123";
  const register = await fetch(`${API_BASE}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  const data = await register.json();
  localStorage.setItem(TOKEN_KEY, data.access_token);
  return data.access_token;
}

export const apiClient = {
  async upload(file: File): Promise<{ id: number }> {
    const t = await authToken();
    const formData = new FormData();
    formData.append("file", file);
    const res = await fetch(`${API_BASE}/upload`, {
      method: "POST",
      headers: { Authorization: "Bearer " + t },
      body: formData,
    });
    if (!res.ok) throw new Error("Upload failed");
    return res.json();
  },

  async analyze(paperId: number): Promise<AnalysisOutput> {
    const t = await authToken();
    const res = await fetch(`${API_BASE}/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + t },
      body: JSON.stringify({ paper_id: paperId }),
    });
    if (!res.ok) throw new Error("Analyze failed");
    return res.json();
  },

  async chat(paperId: number, question: string): Promise<string> {
    const t = await authToken();
    const res = await fetch(`${API_BASE}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + t },
      body: JSON.stringify({ paper_id: paperId, question }),
    });
    if (!res.ok) throw new Error("Chat failed");
    const body = await res.json();
    return body.answer;
  },
};
