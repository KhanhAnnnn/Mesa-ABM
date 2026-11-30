import { useMemo, useState } from 'react'
import { ZoomIn, ZoomOut, RotateCcw } from 'lucide-react'
import {
  RESOURCE_STATUS_COLORS,
  STRATEGY_COLORS,
  VI,
  formatNumber,
  translateAction,
  translateMovementStatus,
  translateResourceStatus,
  translateStrategy,
} from '../localization/vi'
import type { ActivePair, AgentSummary } from '../types/simulation'

interface AgentGridSvgProps {
  width: number
  height: number
  agents: AgentSummary[]
  activePairs: ActivePair[]
  selectedAgentId: number | null
  onSelectAgent: (id: number) => void
  vizMode: 'strategy' | 'resource_status'
  onChangeVizMode: (mode: 'strategy' | 'resource_status') => void
  mobilityEnabled?: boolean
  observedCells?: Array<[number, number]>
  expandedNodes?: Array<[number, number]>
}

export function AgentGridSvg({
  width,
  height,
  agents,
  activePairs,
  selectedAgentId,
  onSelectAgent,
  vizMode,
  onChangeVizMode,
  mobilityEnabled = false,
  observedCells = [],
  expandedNodes = [],
}: AgentGridSvgProps) {
  const [zoom, setZoom] = useState(1)
  const [hovered, setHovered] = useState<AgentSummary | null>(null)
  const [showPath, setShowPath] = useState(true)
  const [showObservation, setShowObservation] = useState(true)
  const [showExpanded, setShowExpanded] = useState(false)
  const [showAllPaths, setShowAllPaths] = useState(false)

  const cellSize = 48
  const pad = 16
  const svgWidth = width * cellSize + pad * 2
  const svgHeight = height * cellSize + pad * 2

  const activeSet = useMemo(() => {
    const s = new Set<number>()
    for (const p of activePairs) {
      s.add(p.agent_a_id)
      s.add(p.agent_b_id)
    }
    return s
  }, [activePairs])

  const agentMap = useMemo(() => {
    const m = new Map<string, AgentSummary>()
    for (const a of agents) {
      m.set(`${a.position[0]},${a.position[1]}`, a)
    }
    return m
  }, [agents])

  const legend =
    vizMode === 'strategy'
      ? [
          { color: STRATEGY_COLORS.always_cooperate, label: VI.strategies.always_cooperate },
          { color: STRATEGY_COLORS.always_defect, label: VI.strategies.always_defect },
          { color: STRATEGY_COLORS.tit_for_tat, label: VI.strategies.tit_for_tat },
          { color: STRATEGY_COLORS.random, label: VI.strategies.random },
        ]
      : [
          { color: RESOURCE_STATUS_COLORS.deficient, label: VI.resourceStatuses.deficient },
          { color: RESOURCE_STATUS_COLORS.sufficient, label: VI.resourceStatuses.sufficient },
          { color: RESOURCE_STATUS_COLORS.surplus, label: VI.resourceStatuses.surplus },
        ]

  const observedSet = useMemo(
    () => new Set(observedCells.map((c) => `${c[0]},${c[1]}`)),
    [observedCells],
  )
  const expandedSet = useMemo(
    () => new Set(expandedNodes.map((c) => `${c[0]},${c[1]}`)),
    [expandedNodes],
  )
  const selectedAgent = useMemo(
    () => agents.find((a) => a.agent_id === selectedAgentId) ?? null,
    [agents, selectedAgentId],
  )

  const toSvgCenter = (coord: [number, number]) => {
    const rowIdx = height - 1 - coord[1]
    return {
      cx: pad + coord[0] * cellSize + cellSize / 2,
      cy: pad + rowIdx * cellSize + cellSize / 2,
    }
  }

  return (
    <div className="app-surface flex flex-col rounded-xl border p-4 shadow-sm">
      <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
        <h3 className="text-sm font-semibold">Không gian lưới tác tử ({width} × {height})</h3>
        <div className="flex flex-wrap items-center gap-2">
          <select
            value={vizMode}
            onChange={(e) => onChangeVizMode(e.target.value as 'strategy' | 'resource_status')}
            className="app-muted rounded-lg border px-2.5 py-1 text-xs font-medium"
          >
            <option value="strategy">Hiển thị theo chiến lược</option>
            <option value="resource_status">Hiển thị theo trạng thái tài nguyên</option>
          </select>
          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => setZoom((z) => Math.min(2, +(z + 0.2).toFixed(1)))}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Phóng to"
            >
              <ZoomIn size={14} />
            </button>
            <button
              type="button"
              onClick={() => setZoom((z) => Math.max(0.6, +(z - 0.2).toFixed(1)))}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Thu nhỏ"
            >
              <ZoomOut size={14} />
            </button>
            <button
              type="button"
              onClick={() => setZoom(1)}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Đặt lại thu phóng"
            >
              <RotateCcw size={14} />
            </button>
          </div>
        </div>
      </div>

      {mobilityEnabled && (
        <div className="mb-2 flex flex-wrap gap-3 text-[11px]">
          <label className="inline-flex cursor-pointer items-center gap-1">
            <input type="checkbox" checked={showPath} onChange={(e) => setShowPath(e.target.checked)} className="accent-blue-500" />
            <span>Hiện đường đi A*</span>
          </label>
          <label className="inline-flex cursor-pointer items-center gap-1">
            <input type="checkbox" checked={showObservation} onChange={(e) => setShowObservation(e.target.checked)} className="accent-sky-400" />
            <span>Hiện vùng quan sát</span>
          </label>
          <label className="inline-flex cursor-pointer items-center gap-1">
            <input type="checkbox" checked={showExpanded} onChange={(e) => setShowExpanded(e.target.checked)} className="accent-purple-400" />
            <span>Hiện ô A* đã khảo sát</span>
          </label>
          <label className="inline-flex cursor-pointer items-center gap-1">
            <input type="checkbox" checked={showAllPaths} onChange={(e) => setShowAllPaths(e.target.checked)} className="accent-amber-400" />
            <span>Hiện tất cả đường đi</span>
          </label>
        </div>
      )}

      <div className="app-muted relative flex-1 overflow-auto rounded-lg border p-2">
        {agents.length === 0 ? (
          <div className="text-muted flex h-64 items-center justify-center text-sm">
            {VI.common.noData}
          </div>
        ) : (
          <div style={{ transform: `scale(${zoom})`, transformOrigin: 'top left' }}>
            <svg
              viewBox={`0 0 ${svgWidth} ${svgHeight}`}
              className="mx-auto block h-auto max-h-[420px] w-full"
              role="img"
              aria-label="Lưới không gian tác tử"
            >
              {Array.from({ length: height }).map((_, rowIdx) =>
                Array.from({ length: width }).map((__, colIdx) => {
                  // Mesa y=0 is bottom; render top-down cleanly
                  const y = height - 1 - rowIdx
                  const x = colIdx
                  const px = pad + x * cellSize
                  const py = pad + rowIdx * cellSize
                  const agent = agentMap.get(`${x},${y}`)
                  const isSelected = agent?.agent_id === selectedAgentId
                  const isActive = agent ? activeSet.has(agent.agent_id) : false
                  const fill = agent
                    ? vizMode === 'strategy'
                      ? STRATEGY_COLORS[agent.strategy]
                      : RESOURCE_STATUS_COLORS[agent.resource_status]
                    : 'transparent'

                  return (
                    <g key={`${x}-${y}`}>
                      <rect
                        x={px}
                        y={py}
                        width={cellSize}
                        height={cellSize}
                        rx={4}
                        className={
                          mobilityEnabled && showExpanded && expandedSet.has(`${x},${y}`)
                            ? 'fill-purple-500/25 stroke-purple-400/50'
                            : mobilityEnabled && showObservation && observedSet.has(`${x},${y}`)
                              ? 'fill-sky-500/15 stroke-sky-400/40'
                              : 'fill-slate-400/10 stroke-slate-500/30'
                        }
                        strokeWidth={1}
                      />
                      {agent && (
                        <g
                          onClick={() => onSelectAgent(agent.agent_id)}
                          onMouseEnter={() => setHovered(agent)}
                          onMouseLeave={() => setHovered((h) => (h?.agent_id === agent.agent_id ? null : h))}
                          className="cursor-pointer"
                        >
                          {isActive && (
                            <circle
                              cx={px + cellSize / 2}
                              cy={py + cellSize / 2}
                              r={cellSize * 0.44}
                              fill="none"
                              stroke="#F97316"
                              strokeWidth={2.5}
                              strokeDasharray="3 2"
                            />
                          )}
                          <circle
                            cx={px + cellSize / 2}
                            cy={py + cellSize / 2}
                            r={cellSize * 0.36}
                            fill={fill}
                            stroke={isSelected ? '#FFFFFF' : '#0F172A'}
                            strokeWidth={isSelected ? 3 : 1.2}
                          />
                          <text
                            x={px + cellSize / 2}
                            y={py + cellSize / 2 - 2}
                            textAnchor="middle"
                            dominantBaseline="central"
                            fontSize={10}
                            fontWeight="700"
                            fill="#0F172A"
                          >
                            {Math.round(agent.current_resources)}
                          </text>
                          <text
                            x={px + cellSize / 2}
                            y={py + cellSize / 2 + 10}
                            textAnchor="middle"
                            dominantBaseline="central"
                            fontSize={8}
                            fontWeight="600"
                            fill="#0F172A"
                          >
                            #{agent.agent_id}
                          </text>
                        </g>
                      )}
                    </g>
                  )
                }),
              )}

              {/* A* Path Overlays */}
              {mobilityEnabled &&
                (showAllPaths ? agents : selectedAgent ? [selectedAgent] : []).map((ag) => {
                  if (!showPath && !showAllPaths) return null
                  if (!ag.remaining_path || ag.remaining_path.length === 0) return null
                  const pts = [ag.position, ...ag.remaining_path]
                    .map((c) => {
                      const { cx, cy } = toSvgCenter(c)
                      return `${cx},${cy}`
                    })
                    .join(' ')
                  const isSel = ag.agent_id === selectedAgentId
                  return (
                    <polyline
                      key={`path-${ag.agent_id}`}
                      points={pts}
                      fill="none"
                      stroke={isSel ? '#38BDF8' : '#F59E0B'}
                      strokeWidth={isSel ? 3 : 1.8}
                      strokeDasharray="5 3"
                      opacity={isSel ? 0.95 : 0.6}
                      pointerEvents="none"
                    />
                  )
                })}
            </svg>
          </div>
        )}
      </div>

      {/* Hover Tooltip Bar */}
      <div className="text-muted mt-2 min-h-[20px] text-xs">
        {hovered ? (
          <span>
            <strong className="text-blue-400">Tác tử #{hovered.agent_id}</strong> •{' '}
            {translateStrategy(hovered.strategy)} • Tài nguyên:{' '}
            <strong>{formatNumber(hovered.current_resources)}</strong> (
            {translateResourceStatus(hovered.resource_status)}) • Hành động:{' '}
            {translateAction(hovered.last_action)}
            {mobilityEnabled && hovered.movement_status
              ? ` • Di chuyển: ${translateMovementStatus(hovered.movement_status)}`
              : ''}
          </span>
        ) : (
          <span>Di chuột lên tác tử để xem nhanh thông tin hoặc nhấn để kiểm tra chi tiết.</span>
        )}
      </div>

      {/* Legend */}
      <div className="mt-2 flex flex-wrap gap-3 text-xs">
        {legend.map((item) => (
          <span key={item.label} className="inline-flex items-center gap-1.5">
            <span
              className="inline-block h-3 w-3 rounded-full border border-slate-700"
              style={{ backgroundColor: item.color }}
            />
            {item.label}
          </span>
        ))}
        <span className="inline-flex items-center gap-1.5">
          <span className="inline-block h-3 w-3 rounded-full border-2 border-dashed border-orange-500" />
          Đang tương tác
        </span>
      </div>
    </div>
  )
}
