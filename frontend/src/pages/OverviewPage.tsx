import {
  ResourceHistogramChart,
  StrategyBarChart,
  TimeSeriesChart,
} from '../charts/SimulationCharts'
import { KpiCard } from '../components/KpiCard'
import {
  VI,
  formatInteger,
  formatNumber,
  formatPercent,
  translateAction,
  translateReason,
  translateStrategy,
  translateTxStatus,
} from '../localization/vi'
import { useSimulation } from '../stores/simulationStore'

export function OverviewPage() {
  const { snapshot } = useSimulation()

  if (!snapshot) {
    return (
      <div className="app-surface rounded-xl border p-8 text-center text-sm">
        {VI.common.loading}
      </div>
    )
  }

  const m = snapshot.metrics
  const latest = snapshot.latest_interaction

  return (
    <div className="space-y-5">
      {/* KPI Grid */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">
        <KpiCard label={VI.metrics.totalAgents} value={formatInteger(m.total_agents)} />
        <KpiCard
          label={VI.metrics.simulationStep}
          value={`${formatInteger(m.step)} / ${formatInteger(snapshot.max_steps)}`}
        />
        <KpiCard
          label={VI.metrics.totalResources}
          value={formatNumber(m.total_resources)}
          sublabel={snapshot.resource_conserved ? VI.metrics.conserved : VI.metrics.notConserved}
          accentClass={snapshot.resource_conserved ? 'text-emerald-400' : 'text-red-400'}
        />
        <KpiCard
          label={VI.metrics.cooperationRate}
          value={formatPercent(m.cooperation_rate)}
          accentClass="text-emerald-400"
        />
        <KpiCard
          label={VI.metrics.defectionRate}
          value={formatPercent(m.defection_rate)}
          accentClass="text-red-400"
        />
        <KpiCard
          label={VI.metrics.sufficiencyRate}
          value={formatPercent(m.resource_sufficiency_rate)}
          accentClass="text-blue-400"
        />
        <KpiCard
          label={VI.metrics.giniCoefficient}
          value={formatNumber(m.gini_coefficient, 4)}
        />
        <KpiCard label={VI.metrics.avgPayoff} value={formatNumber(m.average_payoff)} />
        <KpiCard label={VI.metrics.interactionCount} value={formatInteger(m.interaction_count)} />
        <KpiCard
          label={VI.metrics.transactionCount}
          value={formatInteger(m.successful_transaction_count)}
        />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <TimeSeriesChart
          title="Tỷ lệ hợp tác theo thời gian"
          data={snapshot.metrics_history}
          dataKey="cooperation_rate"
          color="#22C55E"
          unit="%"
          domain={[0, 100]}
        />
        <TimeSeriesChart
          title="Hệ số Gini theo thời gian"
          data={snapshot.metrics_history}
          dataKey="gini_coefficient"
          color="#2563EB"
          domain={[0, 1]}
        />
        <TimeSeriesChart
          title="Tỷ lệ tác tử đủ tài nguyên theo thời gian"
          data={snapshot.metrics_history}
          dataKey="resource_sufficiency_rate"
          color="#38BDF8"
          unit="%"
          domain={[0, 100]}
        />
        <StrategyBarChart
          title="Phân bố chiến lược"
          strategies={snapshot.strategy_metrics}
          metricKey="agent_count"
        />
        <ResourceHistogramChart agents={snapshot.agents} />
        <StrategyBarChart
          title="Điểm lợi ích trung bình theo chiến lược"
          strategies={snapshot.strategy_metrics}
          metricKey="average_cumulative_payoff"
        />
        <TimeSeriesChart
          title="Số lượt di chuyển tích lũy"
          data={snapshot.metrics_history}
          dataKey="total_movements"
          color="#F59E0B"
        />
        <TimeSeriesChart
          title="Số tác tử đang tìm kiếm theo thời gian"
          data={snapshot.metrics_history}
          dataKey="searching_agents_count"
          color="#EC4899"
        />
        <TimeSeriesChart
          title="Số kết nối P2P theo thời gian"
          data={snapshot.metrics_history}
          dataKey="edge_count"
          color="#10B981"
        />
        <TimeSeriesChart
          title="Mật độ mạng P2P theo thời gian"
          data={snapshot.metrics_history}
          dataKey="network_density"
          color="#8B5CF6"
          domain={[0, 1]}
        />
      </div>

      {/* Latest Interaction Summary */}
      <div className="app-surface rounded-xl border p-4 shadow-sm">
        <h3 className="mb-3 text-sm font-semibold">Tương tác gần nhất</h3>
        {!latest ? (
          <p className="text-muted text-sm">{VI.common.noData}</p>
        ) : (
          <div className="grid grid-cols-1 gap-3 text-sm md:grid-cols-2">
            <div className="app-muted rounded-lg border p-3">
              <div className="font-semibold">
                Tác tử #{latest.agent_a_id} ({translateStrategy(latest.strategy_a)})
              </div>
              <div className="mt-1">
                Hành động: <strong>{translateAction(latest.action_a)}</strong> • Điểm lợi ích:{' '}
                <strong>{formatNumber(latest.payoff_a)}</strong>
              </div>
              <div className="text-muted mt-1 text-xs">{translateReason(latest.reason_a)}</div>
            </div>
            <div className="app-muted rounded-lg border p-3">
              <div className="font-semibold">
                Tác tử #{latest.agent_b_id} ({translateStrategy(latest.strategy_b)})
              </div>
              <div className="mt-1">
                Hành động: <strong>{translateAction(latest.action_b)}</strong> • Điểm lợi ích:{' '}
                <strong>{formatNumber(latest.payoff_b)}</strong>
              </div>
              <div className="text-muted mt-1 text-xs">{translateReason(latest.reason_b)}</div>
            </div>
            <div className="text-muted text-xs md:col-span-2">
              Bước {formatInteger(latest.step)} • Tài nguyên đã chuyển:{' '}
              <strong>{formatNumber(latest.transferred_resources)}</strong> {VI.common.unitResource} (
              {translateTxStatus(latest.transaction_status)})
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
