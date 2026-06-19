"use client";

import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts";

type AlertFrequencyPoint = {
  period: string;
  alerts: number;
};

/**
 * Recharts-based time series panel to visualize alert frequency peaks.
 */
export default function TimeSeriesChart(): JSX.Element {
  const chartData: AlertFrequencyPoint[] = [
    { period: "Mon", alerts: 18 },
    { period: "Tue", alerts: 22 },
    { period: "Wed", alerts: 15 },
    { period: "Thu", alerts: 29 },
    { period: "Fri", alerts: 34 },
    { period: "Sat", alerts: 26 },
    { period: "Sun", alerts: 20 }
  ];

  return (
    <article className="h-[380px] rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="mb-4 text-xl font-semibold">Alert Frequency Over Time</h2>
      <ResponsiveContainer width="100%" height="90%">
        <LineChart data={chartData} margin={{ top: 8, right: 16, left: 8, bottom: 8 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
          <XAxis dataKey="period" stroke="#94A3B8" />
          <YAxis stroke="#94A3B8" />
          <Tooltip
            contentStyle={{ backgroundColor: "#0F172A", borderColor: "#334155", borderRadius: "0.75rem" }}
            labelStyle={{ color: "#E2E8F0" }}
          />
          <Legend />
          <Line type="monotone" dataKey="alerts" stroke="#38BDF8" strokeWidth={3} dot={{ r: 3 }} />
        </LineChart>
      </ResponsiveContainer>
    </article>
  );
}
