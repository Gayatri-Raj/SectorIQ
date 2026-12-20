import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "SectorIQ | Global Intelligence",
  description: "AI-powered global sector research and quantitative analysis.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
