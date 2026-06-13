import { ArrowRight, Globe2, LoaderCircle, Radar } from 'lucide-react'

export default function ThreatForm({ value, setValue, onSubmit, loading }) {
  return (
    <form onSubmit={onSubmit} className="panel rounded-2xl p-5 shadow-glow lg:p-7">
      <div className="mb-5 flex items-start justify-between gap-4">
        <div><p className="mb-2 font-mono text-[10px] uppercase tracking-[.2em] text-cyan">New investigation</p><h2 className="text-xl font-semibold text-white">Assess a digital indicator</h2><p className="mt-1 text-sm text-slate-400">Submit a URL, domain, or IP address for autonomous multi-agent analysis.</p></div>
        <div className="hidden rounded-xl border border-cyan/20 bg-cyan/5 p-3 text-cyan sm:block"><Radar className="h-5 w-5" /></div>
      </div>
      <div className="flex flex-col gap-3 sm:flex-row">
        <label className="relative flex-1"><Globe2 className="absolute left-4 top-1/2 h-5 w-5 -translate-y-1/2 text-slate-500" /><span className="sr-only">Threat indicator</span><input value={value} onChange={(e) => setValue(e.target.value)} disabled={loading} placeholder="example.com, 8.8.8.8, or https://..." className="h-14 w-full rounded-xl border border-white/10 bg-black/20 pl-12 pr-4 font-mono text-sm text-white outline-none transition placeholder:text-slate-600 focus:border-cyan/50 focus:ring-4 focus:ring-cyan/5" /></label>
        <button disabled={loading || value.trim().length < 3} className="scan-line flex h-14 min-w-48 items-center justify-center gap-2 rounded-xl bg-cyan px-5 text-sm font-bold text-ink transition hover:bg-[#69f2e2] disabled:cursor-not-allowed disabled:opacity-40">{loading ? <><LoaderCircle className="h-4 w-4 animate-spin" /> Agents working</> : <>Analyze threat <ArrowRight className="h-4 w-4" /></>}</button>
      </div>
      <div className="mt-4 flex flex-wrap gap-x-6 gap-y-2 font-mono text-[10px] uppercase tracking-wider text-slate-600"><span>01 Intelligence</span><span>02 Context</span><span>03 Investigation</span><span>04 Business</span><span>05 Report</span></div>
    </form>
  )
}
