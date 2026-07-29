import type { Metadata } from "next";
import "./globals.css";
import { Providers } from "@/context/providers";

export const metadata: Metadata = {
  title: "PaperMentor",
  description: "AI-powered research paper explainer",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body className="bg-slate-950 text-slate-100 antialiased">
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
