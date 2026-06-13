import { Activity, Bell, Hexagon, ShieldCheck } from 'lucide-react'

export default function Header({ online }) {
  return (
    <header className="border-b border-white/10 bg-ink/80 backdrop-blur-xl sticky top-0 z-20">
      <div className="mx-auto flex max-w-[1480px] items-center justify-between px-5 py-4 lg:px-8">
        <div className="flex items-center gap-3">
          <div className="relative grid h-11 w-11 place-items-center text-cyan"><Hexagon className="absolute h-11 w-11" strokeWidth={1.4} /><ShieldCheck className="h-5 w-5" /></div>
          <div><div className="text-base font-bold tracking-tight">CyberSentinel <span className="text-cyan">AI</span></div><div className="font-mono text-[9px] uppercase tracking-[.24em] text-slate-500">Autonomous risk intelligence</div></div>
        </div>
        <div className="flex items-center gap-3">
          <div className="hidden items-center gap-2 rounded-full border border-white/10 bg-white/[.03] px-3 py-2 text-xs text-slate-400 sm:flex"><Activity className="h-3.5 w-3.5 text-cyan" /><span className={`h-1.5 w-1.5 rounded-full ${online ? 'bg-lime' : 'bg-amber-400'}`} />{online ? 'Systems operational' : 'Checking API'}</div>
          <button className="rounded-xl border border-white/10 p-2.5 text-slate-400 hover:border-cyan/30 hover:text-cyan" aria-label="Notifications"><Bell className="h-4 w-4" /></button>
          <div className="grid h-9 w-9 place-items-center rounded-xl bg-cyan/10 font-mono text-xs font-bold text-cyan">CS</div>
        </div>
      </div>
    </header>
  )
}
