import { useEffect, useState } from 'react'
import { AlertCircle, ArrowUpRight, LockKeyhole, Shield, Sparkles } from 'lucide-react'
import AgentWorkflow from './components/AgentWorkflow'
import Header from './components/Header'
import MetricCards from './components/MetricCards'
import ReportCards from './components/ReportCards'
import ThreatForm from './components/ThreatForm'
import { analyzeThreat, getHealth } from './services/api'

export default function App() {
  const [input, setInput] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [health, setHealth] = useState(null)

  useEffect(() => { getHealth().then(setHealth).catch(() => setHealth(null)) }, [])

  const submit = async (event) => {
    event.preventDefault(); setError(''); setLoading(true); setResult(null)
    try { setResult(await analyzeThreat(input.trim())) }
    catch (err) { setError(err.response?.data?.detail || 'The assessment service could not complete this request.') }
    finally { setLoading(false) }
  }

  return <div className="min-h-screen bg-[radial-gradient(circle_at_75%_0%,rgba(57,230,211,.08),transparent_28%),radial-gradient(circle_at_10%_25%,rgba(92,109,255,.07),transparent_22%)]">
    <Header online={Boolean(health)} />
    <main className="relative mx-auto max-w-[1480px] px-5 py-8 lg:px-8 lg:py-12">
      <div className="mb-8 grid items-end gap-6 lg:grid-cols-[1fr_auto]">
        <div><div className="mb-4 inline-flex items-center gap-2 rounded-full border border-cyan/15 bg-cyan/5 px-3 py-1.5 font-mono text-[9px] uppercase tracking-[.18em] text-cyan"><Sparkles className="h-3 w-3" /> Multi-agent security operations</div><h1 className="max-w-3xl text-3xl font-bold leading-tight tracking-[-.03em] text-white sm:text-5xl">Turn threat intelligence into <span className="text-cyan">decisive business action.</span></h1><p className="mt-4 max-w-2xl text-sm leading-6 text-slate-400 sm:text-base">Autonomous vendor and threat risk assessment for security teams, risk leaders, and executives.</p></div>
        <div className="flex gap-3"><div className="panel rounded-xl px-4 py-3"><p className="font-mono text-[9px] uppercase tracking-wider text-slate-600">Threat intel</p><p className="mt-1 flex items-center gap-2 text-xs font-semibold text-slate-300"><Shield className="h-3.5 w-3.5 text-cyan" />{health?.virustotal === 'configured' ? 'VirusTotal live' : 'Demo intelligence'}</p></div><div className="panel rounded-xl px-4 py-3"><p className="font-mono text-[9px] uppercase tracking-wider text-slate-600">AI analysis</p><p className="mt-1 flex items-center gap-2 text-xs font-semibold text-slate-300"><LockKeyhole className="h-3.5 w-3.5 text-lime" />{health?.gemini === 'configured' ? 'Gemini live' : 'Local engine'}</p></div></div>
      </div>
      <div className="space-y-4"><ThreatForm value={input} setValue={setInput} onSubmit={submit} loading={loading} />
        {error && <div className="flex items-center gap-3 rounded-xl border border-red-400/20 bg-red-400/[.06] px-4 py-3 text-sm text-red-300"><AlertCircle className="h-4 w-4 shrink-0" />{error}</div>}
        {(loading || result) && <AgentWorkflow workflow={result?.agent_workflow} active={loading} />}
        {result ? <><div className="flex flex-wrap items-center justify-between gap-3 pt-4"><div><p className="font-mono text-[10px] uppercase tracking-[.2em] text-cyan">Assessment complete</p><h2 className="mt-1 text-xl font-semibold text-white">{result.input}</h2></div><div className="flex items-center gap-2 rounded-lg border border-white/10 bg-white/[.03] px-3 py-2 font-mono text-[10px] uppercase text-slate-500">{result.input_type}<ArrowUpRight className="h-3 w-3" /></div></div><MetricCards result={result} /><ReportCards result={result} /></> : !loading && <section className="panel grid min-h-48 place-items-center rounded-2xl border-dashed p-8 text-center"><div><div className="mx-auto mb-4 grid h-12 w-12 place-items-center rounded-2xl border border-white/10 bg-white/[.02] text-slate-600"><Shield className="h-5 w-5" /></div><h3 className="text-sm font-semibold text-slate-300">Your assessment workspace is ready</h3><p className="mt-2 text-xs text-slate-500">Submit an indicator above to activate the agent team.</p></div></section>}
      </div>
    </main>
    <footer className="mx-auto flex max-w-[1480px] flex-col justify-between gap-2 border-t border-white/[.06] px-5 py-6 font-mono text-[9px] uppercase tracking-wider text-slate-700 sm:flex-row lg:px-8"><span>CyberSentinel AI / Security intelligence platform</span><span>Built for rapid, evidence-led decisions</span></footer>
  </div>
}
