import type { Metadata } from "next";

import "@/styles/globals.css";

export const metadata: Metadata = {
  title: "StoreGard",
  description: "서울 외식 프랜차이즈 본사용 위생·인허가 리스크 우선순위 SaaS",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ko">
      <body>{children}</body>
    </html>
  );
}
