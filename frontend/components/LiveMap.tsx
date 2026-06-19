"use client";

import { ShieldAlert } from "lucide-react";

/**
 * Placeholder panel for rendering a real-time Ukrainian regional alert map.
 */
export default function LiveMap(): JSX.Element {
  const sampleRegions: Array<{ name: string; risk: "Low" | "Medium" | "High" }> = [
    { name: "Kyiv", risk: "Medium" },
    { name: "Kharkiv", risk: "High" },
    { name: "Lviv", risk: "Low" }
  ];

  return (
    <article className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="mb-4 flex items-center gap-2">
        <ShieldAlert className="h-5 w-5 text-red-400" />
        <h2 className="text-xl font-semibold">Live Regional Alert Map</h2>
      </div>
      <p className="mb-4 text-sm text-slate-400">
        Placeholder module for real-time geospatial alert rendering across Ukraine.
      </p>
      <ul className="space-y-2 text-sm">
        {sampleRegions.map((region) => (
          <li key={region.name} className="flex items-center justify-between rounded-lg bg-slate-800 px-3 py-2">
            <span>{region.name}</span>
            <span
              className={`font-semibold ${
                region.risk === "High"
                  ? "text-red-400"
                  : region.risk === "Medium"
                    ? "text-amber-400"
                    : "text-emerald-400"
              }`}
            >
              {region.risk}
            </span>
          </li>
        ))}
      </ul>
    </article>
  );
}
