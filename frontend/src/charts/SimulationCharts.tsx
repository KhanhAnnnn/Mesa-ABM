import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import {
  STRATEGY_COLORS,
  VI,
  formatNumber,
  formatPercent,
  translateStrategy,
} from '../localization/vi'
import type { AgentSummary, StrategyMetrics, SystemMetrics } from '../types/simulation'

export function TimeSeriesChart({
  title,
  data,
  dataKey,
  color,
  unit = '',
  domain,
}: {
  title: string
  data: SystemMetrics[]
  dataKey: keyof SystemMetrics
  color: string
  unit?: string
  domain?: [number, number]
}) {
  const valid = data.filter((d) => d[dataKey] !== null && d[dataKey] !== undefined)

  return (
    <div className="app-surface rounded-xl border p-4 shadow-sm">
      <h4 className="mb-3 text-sm font-semibold">{title}</h4>
      {valid.length === 0 ? (
        <div className="text-muted flex h-56 items-center justify-center text-sm">
          {VI.common.noData}
        </div>
      ) : (
        <div className="h-56 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={valid}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
              <XAxis
                dataKey="step"
                tick={{ fontSize: 11, fill: '#94A3B8' }}
                label={{ value: 'Bước', position: 'insideBottomRight', offset: -4, fontSize: 11, fill: '#94A3B8' }}
              />
              <YAxis
                domain={domain}
                tick={{ fontSize: 11, fill: '#94A3B8' }}
                width={46}
              />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0F172A',
                  borderColor: '#334155',
                  borderRadius: '8px',
                  fontSize: '12px',
                  color: '#F8FAFC',
                }}
                formatter={(val: number) => [
                  unit === '%' ? formatPercent(val) : `${formatNumber(val)} ${unit}`.trim(),
                  title,
                ]}
                labelFormatter={(lbl) => `Bước ${lbl}`}
              />
              <Line
                type="monotone"
                dataKey={dataKey as string}
                stroke={color}
                strokeWidth={2.2}
                dot={false}
                isAnimationActive={false}
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  )
}

export function StrategyBarChart({
  title,
  strategies,
  metricKey,
}: {
  title: string
  strategies: StrategyMetrics[]
  metricKey: 'average_cumulative_payoff' | 'average_resources' | 'agent_count'
}) {
  const rows = strategies
    .filter((s) => s.agent_count > 0)
    .map((s) => ({
      name: translateStrategy(s.strategy),
      strategy: s.strategy,
      value: Number(s[metricKey] ?? 0),
    }))

  return (
    <div className="app-surface rounded-xl border p-4 shadow-sm">
      <h4 className="mb-3 text-sm font-semibold">{title}</h4>
      {rows.length === 0 ? (
        <div className="text-muted flex h-56 items-center justify-center text-sm">
          {VI.common.noData}
        </div>
      ) : (
        <div className="h-56 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={rows}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
              <XAxis dataKey="name" tick={{ fontSize: 11, fill: '#94A3B8' }} />
              <YAxis tick={{ fontSize: 11, fill: '#94A3B8' }} width={46} />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0F172A',
                  borderColor: '#334155',
                  borderRadius: '8px',
                  fontSize: '12px',
                  color: '#F8FAFC',
                }}
                formatter={(val: number) => [formatNumber(val), title]}
              />
              <Bar dataKey="value" radius={[6, 6, 0, 0]} isAnimationActive={false}>
                {rows.map((entry) => (
                  <Cell key={entry.strategy} fill={STRATEGY_COLORS[entry.strategy]} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  )
}

export function ResourceHistogramChart({ agents }: { agents: AgentSummary[] }) {
  const bins = Array.from({ length: 10 }, (_, idx) => ({
    range: `${idx * 10}-${(idx + 1) * 10}`,
    count: 0,
  }))
  for (const a of agents) {
    const bIdx = Math.min(9, Math.max(0, Math.floor(a.current_resources / 10)))
    bins[bIdx].count += 1
  }

  return (
    <div className="app-surface rounded-xl border p-4 shadow-sm">
      <h4 className="mb-3 text-sm font-semibold">Phân bố tài nguyên giữa các tác tử</h4>
      {agents.length === 0 ? (
        <div className="text-muted flex h-56 items-center justify-center text-sm">
          {VI.common.noData}
        </div>
      ) : (
        <div className="h-56 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={bins}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
              <XAxis dataKey="range" tick={{ fontSize: 10, fill: '#94A3B8' }} />
              <YAxis tick={{ fontSize: 11, fill: '#94A3B8' }} width={36} allowDecimals={false} />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0F172A',
                  borderColor: '#334155',
                  borderRadius: '8px',
                  fontSize: '12px',
                  color: '#F8FAFC',
                }}
                formatter={(val: number) => [val, 'Số tác tử']}
              />
              <Legend wrapperStyle={{ fontSize: '11px' }} />
              <Bar dataKey="count" name="Số lượng tác tử" fill="#2563EB" radius={[4, 4, 0, 0]} isAnimationActive={false} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  )
}
