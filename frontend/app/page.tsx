import LiveMap from "../components/LiveMap";
import Settings from "../components/Settings";
import TimeSeriesChart from "../components/TimeSeriesChart";

/**
 * Primary dashboard page for GuardianEye analytics.
 */
export default function HomePage(): JSX.Element {
  return (
    <main className="mx-auto flex min-h-screen max-w-7xl flex-col gap-6 p-6">
      <header className="rounded-2xl border border-slate-800 bg-slate-900 p-6 shadow-lg">
        <h1 className="text-3xl font-bold tracking-tight">GuardianEye</h1>
        <p className="mt-2 text-slate-300">Ukraine Air Raid Defense Analytics Dashboard</p>
      </header>

      <section className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <LiveMap />
        </div>
        <div className="lg:col-span-1">
          <Settings />
        </div>
      </section>

      <section>
        <TimeSeriesChart />
      </section>
    </main>
  );
}
