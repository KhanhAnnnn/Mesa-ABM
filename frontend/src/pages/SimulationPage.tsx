import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import {
  Pause,
  Play,
  RotateCcw,
  SkipForward,
  Square,
} from 'lucide-react'
import { TimeSeriesChart } from '../charts/SimulationCharts'
import { AgentGridSvg } from '../components/AgentGridSvg'
import { KpiCard } from '../components/KpiCard'
import { P2PNetworkGraph } from '../components/P2PNetworkGraph'
import { SimulationConfigPanel } from '../components/SimulationConfigPanel'
import {
  VI,
  formatInteger,
  formatNumber,
  formatPercent,
  translateAction,
  translateStatus,
  translateStrategy,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'

export function SimulationPage() {
  const {
    snapshot,
    selectedAgentId,
    setSelectedAgentId,
    vizMode,
    setVizMode,
    startSimulation,
    pauseSimulation,
    resumeSimulation,
    stepSimulation,
    stopSimulation,
    resetSimulation,
    updateSpeed,
  } = useSimulation()

  const [speedMs, setSpeedMs] = useState(snapshot?.speed_ms ?? 150)

  const mobilityEnabled = Boolean(snapshot?.config.mobility?.mobility_enabled)

  const { data: network } = useQuery({
    queryKey: ['network', snapshot?.simulation_id, snapshot?.step],
    queryFn: api.getNetwork,
    enabled: Boolean(snapshot),
  })

  const { data: obsData } = useQuery({
    queryKey: ['agent-obs', selectedAgentId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentObservation(selectedAgentId!),
    enabled: mobilityEnabled && selectedAgentId !== null,
  })

  const { data: pathData } = useQuery({
    queryKey: ['agent-path-grid', selectedAgentId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentPath(selectedAgentId!),
    enabled: mobilityEnabled && selectedAgentId !== null,
  })

  if (!snapshot) {
    return (
      <div className="app-surface rounded-xl border p-8 text-center text-sm">
        {VI.common.loading}
      </div>
    )
  }

  const isRunning = snapshot.status === 'running'
  const isPaused = snapshot.status === 'paused'
  const isTerminal = snapshot.status === 'completed' || snapshot.status === 'stopped'
  const progressPct = Math.min(100, (snapshot.step / Math.max(1, snapshot.max_steps)) * 100)
  const m = snapshot.metrics

  return (
    <div className="space-y-4">
      {/* Top Controls + Progress + KPIs */}
      <div className="app-surface rounded-xl border p-4 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2">
            {!isRunning && !isPaused && (
              <button
                type="button"
                disabled={isTerminal}
                onClick={startSimulation}
                className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-emerald-500 disabled:opacity-50"
              >
                <Play size={14} /> {VI.buttons.start}
              </button>
            )}
            {isRunning && (
              <button
                type="button"
                onClick={pauseSimulation}
                className="inline-flex items-center gap-1.5 rounded-lg bg-amber-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-amber-500"
              >
                <Pause size={14} /> {VI.buttons.pause}
              </button>
            )}
            {isPaused && (
              <button
                type="button"
                onClick={resumeSimulation}
                className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-emerald-500"
              >
                <Play size={14} /> {VI.buttons.resume}
              </button>
            )}
            <button
              type="button"
              disabled={isRunning || isTerminal}
              onClick={stepSimulation}
              className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-3 py-2 text-xs font-medium hover:opacity-80 disabled:opacity-50"
            >
              <SkipForward size={14} /> {VI.buttons.step}
            </button>
            <button
              type="button"
              disabled={isTerminal || snapshot.status === 'initialized'}
              onClick={stopSimulation}
              className="inline-flex items-center gap-1.5 rounded-lg bg-red-600 px-3 py-2 text-xs font-semibold text-white hover:bg-red-500 disabled:opacity-50"
            >
              <Square size={14} /> {VI.buttons.stop}
            </button>
            <button
              type="button"
              disabled={isRunning}
              onClick={resetSimulation}
              className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-3 py-2 text-xs font-medium hover:opacity-80 disabled:opacity-50"
            >
              <RotateCcw size={14} /> {VI.buttons.reset}
            </button>
          </div>

          <div className="flex items-center gap-3 text-xs">
            <span className="text-muted">Tốc độ ({speedMs} ms/bước):</span>
            <input
              type="range"
              min={20}
              max={1000}
              step={20}
              value={speedMs}
              onChange={(e) => {
                const v = Number(e.target.value)
                setSpeedMs(v)
                updateSpeed(v)
              }}
              className="w-28 accent-blue-600"
            />
            <span className="app-muted rounded-md border px-2 py-1 font-semibold">
              {translateStatus(snapshot.status)}
            </span>
          </div>
        </div>

        {/* Progress bar */}
        <div className="mt-3">
          <div className="text-muted mb-1 flex justify-between text-xs">
            <span>Tiến trình mô phỏng</span>
            <span>
              {formatInteger(snapshot.step)} / {formatInteger(snapshot.max_steps)} bước (
              {formatPercent(progressPct)})
            </span>
          </div>
          <div className="h-2 w-full overflow-hidden rounded-full bg-slate-700/40">
            <div
              className="h-full bg-blue-600 transition-all duration-150"
              style={{ width: `${progressPct}%` }}
            />
          </div>
        </div>
      </div>

      {/* KPI Row */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
        <KpiCard label={VI.metrics.totalAgents} value={formatInteger(m.total_agents)} />
        <KpiCard label={VI.metrics.cooperationRate} value={formatPercent(m.cooperation_rate)} accentClass="text-emerald-400" />
        <KpiCard label={VI.metrics.giniCoefficient} value={formatNumber(m.gini_coefficient, 4)} />
        <KpiCard label={VI.metrics.sufficiencyRate} value={formatPercent(m.resource_sufficiency_rate)} accentClass="text-blue-400" />
        <KpiCard label={VI.metrics.avgPayoff} value={formatNumber(m.average_payoff)} />
        <KpiCard label={VI.metrics.transactionCount} value={formatInteger(m.successful_transaction_count)} />
      </div>

      {/* Main Workspace: Grid + P2P Network + Config Panel */}
      <div className="grid grid-cols-1 gap-4 xl:grid-cols-12">
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-2 xl:col-span-8">
          <AgentGridSvg
            width={snapshot.config.grid_width}
            height={snapshot.config.grid_height}
            agents={snapshot.agents}
            activePairs={snapshot.active_pairs}
            selectedAgentId={selectedAgentId}
            onSelectAgent={setSelectedAgentId}
            vizMode={vizMode}
            onChangeVizMode={setVizMode}
            mobilityEnabled={mobilityEnabled}
            observedCells={obsData?.observed_cells ?? []}
            expandedNodes={pathData?.astar?.expanded_nodes ?? []}
          />
          <P2PNetworkGraph
            network={network ?? null}
            vizMode={vizMode}
            selectedAgentId={selectedAgentId}
            onSelectAgent={setSelectedAgentId}
          />
        </div>
        <div className="xl:col-span-4">
          <SimulationConfigPanel collapsible />
        </div>
      </div>

      {/* Bottom Time-series Charts & Latest Interaction */}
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
      </div>

      {snapshot.latest_interaction && (
        <div className="app-surface rounded-xl border p-3.5 text-xs">
          <span className="font-semibold text-blue-400">Tương tác gần nhất (Bước {snapshot.latest_interaction.step}): </span>
          Tác tử #{snapshot.latest_interaction.agent_a_id} ({translateStrategy(snapshot.latest_interaction.strategy_a)}) chọn{' '}
          <strong>{translateAction(snapshot.latest_interaction.action_a)}</strong> vs Tác tử #
          {snapshot.latest_interaction.agent_b_id} ({translateStrategy(snapshot.latest_interaction.strategy_b)}) chọn{' '}
          <strong>{translateAction(snapshot.latest_interaction.action_b)}</strong> • Tài nguyên chuyển:{' '}
          <strong>{formatNumber(snapshot.latest_interaction.transferred_resources)}</strong>
        </div>
      )}
    </div>
  )
}
