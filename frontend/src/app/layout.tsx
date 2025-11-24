import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "LangChain Chatbot Portfolio",
  description: "AI Chatbot with LangChain, LangGraph, and MCP",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ja">
      <body>{children}</body>
    </html>
  );
}
