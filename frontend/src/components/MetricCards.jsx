import { AlertTriangle, Crosshair, Gauge } from 'lucide-react'

const severityStyle = { Critical: 'text-red-400 bg-red-400/10 border-red-400/20', High: 'text-orange-400 bg-orange-400/10 border-orange-400/20', Medium: 'text-amber-300 bg-amber-300/10 border-amber-300/20', Low: 'text-lime bg-lime/10 border-lime/20' }

export default function MetricCards({ result }) {
  const metrics = [
    { label: 'Risk score', value: `${result.risk_score}`, suffix: '/100', icon: Gauge, color: result.risk_score >= 80 ? 'text-red-400' : result.risk_score >= 60 ? 'text-orange-400' : result.risk_score >= 30 ? 'text-amber-300' : 'text-lime' },
    { label: 'Severity', value: result.severity, icon: AlertTriangle, badge: severityStyle[result.severity] },
    { label: 'Threat category', value: result.category, icon: Crosshair, color: 'text-cyan' },
  ]
  return <div className="grid gap-4 md:grid-cols-3">{metrics.map(({ label, value, suffix, icon: Icon, color, badge }) => <div key={label} className="panel rounded-2xl p-5"><div className="mb-6 flex items-center justify-between text-slate-500"><span className="font-mono text-[10px] uppercase tracking-[.18em]">{label}</span><Icon className="h-4 w-4" /></div><div className={badge ? `inline-flex rounded-lg border px-3 py-1.5 text-2xl font-bold ${badge}` : `text-3xl font-bold tracking-tight ${color}`}><span>{value}</span>{suffix && <span className="ml-1 self-end pb-1 text-xs font-medium text-slate-500">{suffix}</span>}</div></div>)}</div>
}
