import { BriefcaseBusiness, CheckCircle2, ClipboardList, FileText, Fingerprint } from 'lucide-react'

function Card({ icon: Icon, eyebrow, title, children, className = '' }) {
  return <section className={`panel rounded-2xl p-5 lg:p-6 ${className}`}><div className="mb-4 flex items-center gap-3"><div className="rounded-lg border border-cyan/15 bg-cyan/5 p-2 text-cyan"><Icon className="h-4 w-4" /></div><div><p className="font-mono text-[9px] uppercase tracking-[.2em] text-slate-500">{eyebrow}</p><h3 className="text-sm font-semibold text-white">{title}</h3></div></div>{children}</section>
}

export default function ReportCards({ result }) {
  return <div className="grid gap-4 lg:grid-cols-2">
    <Card icon={FileText} eyebrow={`${result.priority_level} priority`} title="Executive summary"><p className="text-sm leading-7 text-slate-300">{result.executive_summary}</p></Card>
    <Card icon={BriefcaseBusiness} eyebrow="Enterprise exposure" title="Business impact"><p className="text-sm leading-7 text-slate-300">{result.business_impact}</p></Card>
    <Card icon={ClipboardList} eyebrow="Response plan" title="Recommendations"><div className="space-y-3">{result.recommendations.map((item, i) => <div key={`${item}-${i}`} className="flex gap-3 text-sm leading-6 text-slate-300"><CheckCircle2 className="mt-1 h-4 w-4 shrink-0 text-lime" /><span>{item}</span></div>)}</div></Card>
    <Card icon={Fingerprint} eyebrow={`${result.confidence}% confidence`} title="Assessment evidence"><div className="space-y-3">{result.evidence.map((item, i) => <div key={item} className="flex items-start gap-3 border-b border-white/[.06] pb-3 text-sm text-slate-400 last:border-0 last:pb-0"><span className="font-mono text-[10px] text-cyan">0{i + 1}</span><span>{item}</span></div>)}</div></Card>
  </div>
}
