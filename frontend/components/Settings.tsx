"use client";

import { useState } from "react";

type ThemeMode = "dark" | "light";
type Language = "en" | "uk";

/**
 * Dashboard configuration panel for theme and language settings.
 */
export default function Settings(): JSX.Element {
  const [theme, setTheme] = useState<ThemeMode>("dark");
  const [language, setLanguage] = useState<Language>("en");
  const [errorMessage, setErrorMessage] = useState<string>("");

  const applyTheme = (nextTheme: ThemeMode): void => {
    try {
      setTheme(nextTheme);
      const htmlElement = document.documentElement;
      if (nextTheme === "dark") {
        htmlElement.classList.add("dark");
      } else {
        htmlElement.classList.remove("dark");
      }
      localStorage.setItem("guardianeye.theme", nextTheme);
      setErrorMessage("");
    } catch (error) {
      setErrorMessage(`Theme update failed: ${String(error)}`);
    }
  };

  const applyLanguage = (nextLanguage: Language): void => {
    try {
      setLanguage(nextLanguage);
      localStorage.setItem("guardianeye.language", nextLanguage);
      setErrorMessage("");
    } catch (error) {
      setErrorMessage(`Language update failed: ${String(error)}`);
    }
  };

  return (
    <aside className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="mb-4 text-xl font-semibold">Settings</h2>

      <div className="mb-4 space-y-2">
        <p className="text-sm font-medium text-slate-300">Theme</p>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => applyTheme("dark")}
            className={`rounded-lg px-3 py-2 text-sm ${
              theme === "dark" ? "bg-cyan-600 text-white" : "bg-slate-800 text-slate-300"
            }`}
          >
            Dark
          </button>
          <button
            type="button"
            onClick={() => applyTheme("light")}
            className={`rounded-lg px-3 py-2 text-sm ${
              theme === "light" ? "bg-cyan-600 text-white" : "bg-slate-800 text-slate-300"
            }`}
          >
            Light
          </button>
        </div>
      </div>

      <div className="space-y-2">
        <p className="text-sm font-medium text-slate-300">Language</p>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => applyLanguage("en")}
            className={`rounded-lg px-3 py-2 text-sm ${
              language === "en" ? "bg-cyan-600 text-white" : "bg-slate-800 text-slate-300"
            }`}
          >
            English
          </button>
          <button
            type="button"
            onClick={() => applyLanguage("uk")}
            className={`rounded-lg px-3 py-2 text-sm ${
              language === "uk" ? "bg-cyan-600 text-white" : "bg-slate-800 text-slate-300"
            }`}
          >
            Українська
          </button>
        </div>
      </div>

      {errorMessage ? <p className="mt-4 text-xs text-red-400">{errorMessage}</p> : null}
    </aside>
  );
}
