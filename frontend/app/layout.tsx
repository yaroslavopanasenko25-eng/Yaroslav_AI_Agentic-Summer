import type { Metadata } from "next";
import type { ReactNode } from "react";

/**
 * Root metadata and dark-theme-first layout container.
 */
export const metadata: Metadata = {
  title: "GuardianEye Dashboard",
  description: "Ukraine Air Raid Defense Analytics"
};

type RootLayoutProps = {
  children: ReactNode;
};

/**
 * Application shell with dark mode styling applied by default.
 */
export default function RootLayout({ children }: RootLayoutProps): JSX.Element {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-slate-950 text-slate-100 antialiased">{children}</body>
    </html>
  );
}
