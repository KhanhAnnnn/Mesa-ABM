import React from 'react'

interface KpiCardProps {
  label: string
  value: string
  sublabel?: string
  accentClass?: string
}

export function KpiCard({ label, value, sublabel, accentClass }: KpiCardProps) {
  return (
    <div className="app-surface rounded-xl border p-3.5 shadow-sm transition-colors">
      <div className="text-muted text-xs font-medium">{label}</div>
      <div className={`mt-1 text-xl font-bold tracking-tight ${accentClass ?? ''}`}>
        {value}
      </div>
      {sublabel && <div className="text-muted mt-0.5 text-[11px]">{sublabel}</div>}
    </div>
  )
}
