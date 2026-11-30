import { useMemo, useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import { PathfindingInspector } from '../components/PathfindingInspector'
import {
  VI,
  formatInteger,
  formatNumber,
  translateAction,
  translateMovementReason,
  translateMovementStatus,
  translateReason,
  translateReplanTrigger,
  translateResourceStatus,
  translateStrategy,
  translateTxStatus,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'
import type { ResourceStatusKey, StrategyKey } from '../types/simulation'

export function AgentInspectorPage() {
  const { snapshot, selectedAgentId, setSelectedAgentId } = useSimulation()
  const [searchId, setSearchId] = useState('')
  const [strategyFilter, setStrategyFilter] = useState<'all' | StrategyKey>('all')
  const [statusFilter, setStatusFilter] = useState<'all' | ResourceStatusKey>('all')
  const [sortBy, setSortBy] = useState<'id' | 'resources' | 'payoff'>('id')

  const filteredAgents = useMemo(() => {
    if (!snapshot) return []
    const list = snapshot.agents.filter((a) => {
      if (searchId.trim() && !String(a.agent_id).includes(searchId.trim())) return false
      if (strategyFilter !== 'all' && a.strategy !== strategyFilter) return false
      if (statusFilter !== 'all' && a.resource_status !== statusFilter) return false
      return true
    })
    return [...list].sort((a, b) => {
      if (sortBy === 'resources') return b.current_resources - a.current_resources
      if (sortBy === 'payoff') return b.cumulative_payoff - a.cumulative_payoff
      return a.agent_id - b.agent_id
    })
  }, [snapshot, searchId, strategyFilter, statusFilter, sortBy])

  const activeId = selectedAgentId ?? filteredAgents[0]?.agent_id ?? null

  const { data: detail } = useQuery({
    queryKey: ['agent-detail', activeId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentDetail(activeId!),
    enabled: activeId !== null,
  })

  const { data: mobDetail } = useQuery({
    queryKey: ['agent-mobility', activeId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentMobility(activeId!),
    enabled: activeId !== null,
  })

  const { data: movHistory } = useQuery({
    queryKey: ['agent-movements', activeId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getMovements({ agent_id: activeId!, limit: 15, offset: 0 }),
    enabled: activeId !== null && Boolean(snapshot?.config.mobility?.mobility_enabled),
  })

  const { data: searchMem } = useQuery({
    queryKey: ['agent-search-mem', activeId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentSearchMemory(activeId!),
    enabled: activeId !== null && Boolean(snapshot?.config.mobility?.resource_search_memory),
  })

  if (!snapshot) {
    return <div className="app-surface rounded-xl border p-8 text-center text-sm">{VI.common.loading}</div>
  }

  return (
    <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
      {/* Left: Filterable Agent List */}
      <div className="app-surface flex flex-col rounded-xl border p-4 shadow-sm lg:col-span-4">
        <h3 className="mb-3 text-sm font-semibold">Danh sách tác tử ({filteredAgents.length})</h3>
        <div className="mb-3 space-y-2 text-xs">
          <input
            type="text"
            placeholder="Tìm theo mã tác tử..."
            value={searchId}
            onChange={(e) => setSearchId(e.target.value)}
            className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm"
          />
          <div className="grid grid-cols-2 gap-2">
            <select
              value={strategyFilter}
              onChange={(e) => setStrategyFilter(e.target.value as 'all' | StrategyKey)}
              className="app-muted rounded-lg border px-2 py-1.5"
            >
              <option value="all">Tất cả chiến lược</option>
              <option value="always_cooperate">{translateStrategy('always_cooperate')}</option>
              <option value="always_defect">{translateStrategy('always_defect')}</option>
              <option value="tit_for_tat">{translateStrategy('tit_for_tat')}</option>
              <option value="random">{translateStrategy('random')}</option>
            </select>
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value as 'all' | ResourceStatusKey)}
              className="app-muted rounded-lg border px-2 py-1.5"
            >
              <option value="all">Tất cả trạng thái</option>
              <option value="deficient">{translateResourceStatus('deficient')}</option>
              <option value="sufficient">{translateResourceStatus('sufficient')}</option>
              <option value="surplus">{translateResourceStatus('surplus')}</option>
            </select>
          </div>
          <select
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value as 'id' | 'resources' | 'payoff')}
            className="app-muted w-full rounded-lg border px-2 py-1.5"
          >
            <option value="id">Sắp xếp theo mã tác tử</option>
            <option value="resources">Sắp xếp theo tài nguyên (giảm dần)</option>
            <option value="payoff">Sắp xếp theo điểm lợi ích (giảm dần)</option>
          </select>
        </div>

        <div className="max-h-[540px] space-y-1.5 overflow-y-auto pr-1">
          {filteredAgents.map((a) => (
            <button
              key={a.agent_id}
              type="button"
              onClick={() => setSelectedAgentId(a.agent_id)}
              className={`w-full rounded-lg border px-3 py-2 text-left text-xs transition-colors ${
                activeId === a.agent_id
                  ? 'border-blue-500 bg-blue-600/20'
                  : 'app-muted hover:opacity-85'
              }`}
            >
              <div className="flex items-center justify-between font-semibold">
                <span>Tác tử #{a.agent_id}</span>
                <span>{formatNumber(a.current_resources)} {VI.common.unitResource}</span>
              </div>
              <div className="text-muted mt-0.5 flex justify-between text-[11px]">
                <span>{translateStrategy(a.strategy)}</span>
                <span>Lợi ích: {formatNumber(a.cumulative_payoff)}</span>
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Right: Agent Detail */}
      <div className="space-y-4 lg:col-span-8">
        {!detail ? (
          <div className="app-surface rounded-xl border p-8 text-center text-sm">
            {VI.common.noData}
          </div>
        ) : (
          <>
            <div className="app-surface rounded-xl border p-4 shadow-sm">
              <h3 className="mb-3 text-base font-semibold">
                Thông tin chi tiết: Tác tử #{detail.agent_id}
              </h3>
              <div className="grid grid-cols-2 gap-3 text-xs sm:grid-cols-4">
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Chiến lược</div>
                  <div className="mt-0.5 font-semibold">{translateStrategy(detail.strategy)}</div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Vị trí</div>
                  <div className="mt-0.5 font-semibold">
                    {detail.position ? `(${detail.position[0]}, ${detail.position[1]})` : VI.common.na}
                  </div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Tài nguyên ban đầu</div>
                  <div className="mt-0.5 font-semibold">{formatNumber(detail.initial_resources)}</div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Tài nguyên hiện tại</div>
                  <div className="mt-0.5 font-semibold">{formatNumber(detail.current_resources)}</div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Trạng thái tài nguyên</div>
                  <div className="mt-0.5 font-semibold">{translateResourceStatus(detail.resource_status)}</div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Điểm lợi ích tích lũy</div>
                  <div className="mt-0.5 font-semibold">{formatNumber(detail.cumulative_payoff)}</div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Hợp tác / Không hợp tác</div>
                  <div className="mt-0.5 font-semibold">
                    {formatInteger(detail.cooperation_count)} / {formatInteger(detail.defection_count)}
                  </div>
                </div>
                <div className="app-muted rounded-lg border p-2.5">
                  <div className="text-muted">Đã gửi / Đã nhận</div>
                  <div className="mt-0.5 font-semibold">
                    {formatNumber(detail.resources_sent)} / {formatNumber(detail.resources_received)}
                  </div>
                </div>
              </div>
              <div className="text-muted mt-3 text-xs">
                Hành động gần nhất: <strong>{translateAction(detail.last_action)}</strong> • Lân cận:{' '}
                {detail.neighbors.length > 0
                  ? detail.neighbors.map((n) => `#${n.agent_id}`).join(', ')
                  : 'Không có'}
              </div>
            </div>

            {/* V1.2 Thông tin tìm kiếm và di chuyển */}
            {mobDetail && (
              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-3 text-sm font-semibold">Thông tin tìm kiếm và di chuyển</h4>
                <div className="grid grid-cols-2 gap-2.5 text-xs sm:grid-cols-4">
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Trạng thái di chuyển</div>
                    <div className="font-semibold">{translateMovementStatus(mobDetail.movement_status)}</div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Vị trí ban đầu</div>
                    <div className="font-semibold">
                      {mobDetail.initial_position ? `(${mobDetail.initial_position[0]}, ${mobDetail.initial_position[1]})` : VI.common.na}
                    </div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Số lượt di chuyển</div>
                    <div className="font-semibold">{formatInteger(mobDetail.movement_count)}</div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Quãng đường đã đi</div>
                    <div className="font-semibold">{formatNumber(mobDetail.total_distance_traveled)}</div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Tác tử mục tiêu</div>
                    <div className="font-semibold">
                      {mobDetail.target_agent_id ? `#${mobDetail.target_agent_id} (${formatNumber(mobDetail.target_resources_at_plan)} đv)` : 'Không có'}
                    </div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Bán kính / Đang quan sát</div>
                    <div className="font-semibold">
                      R={mobDetail.observation_radius} ({formatInteger(mobDetail.observed_agents_count)} tác tử)
                    </div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Đường đi (Ban đầu / Còn lại)</div>
                    <div className="font-semibold">
                      {formatInteger(mobDetail.planned_path_length)} / {formatInteger(mobDetail.remaining_path_length)}
                    </div>
                  </div>
                  <div className="app-muted rounded-lg border p-2">
                    <div className="text-muted">Chạy A* / Lập lại kế hoạch</div>
                    <div className="font-semibold">
                      {formatInteger(mobDetail.pathfinding_count)} / {formatInteger(mobDetail.replan_count)}
                    </div>
                  </div>
                </div>
                {mobDetail.last_replan_reason && (
                  <div className="text-muted mt-2 text-xs">
                    Lý do lập lại kế hoạch gần nhất: <strong>{translateReplanTrigger(mobDetail.last_replan_reason)}</strong>
                  </div>
                )}
              </div>
            )}

            <PathfindingInspector agentId={activeId} />

            {searchMem && searchMem.enabled && (
              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-2 text-sm font-semibold">Bộ nhớ tìm kiếm tài nguyên (độc lập với Tit-for-Tat)</h4>
                {Object.keys(searchMem.entries).length === 0 ? (
                  <p className="text-muted text-xs">{VI.common.noData}</p>
                ) : (
                  <div className="grid grid-cols-1 gap-2 text-xs sm:grid-cols-2">
                    {Object.entries(searchMem.entries).map(([tid, e]) => (
                      <div key={tid} className="app-muted rounded border p-2.5">
                        <div className="font-semibold">Đối tác #{tid}</div>
                        <div className="text-muted mt-0.5">
                          Thành công: {e.successful_requests} • Từ chối liên tiếp: {e.consecutive_refusals} • Tránh đến bước:{' '}
                          {e.avoid_until_step ?? 'Không'}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            {movHistory && movHistory.items.length > 0 && (
              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-2 text-sm font-semibold">Lịch sử di chuyển của tác tử</h4>
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead className="text-muted border-b border-inherit">
                      <tr>
                        <th className="py-1.5 pr-3">Bước</th>
                        <th className="py-1.5 pr-3">Vị trí cũ → mới</th>
                        <th className="py-1.5 pr-3">Mục tiêu</th>
                        <th className="py-1.5">Lý do</th>
                      </tr>
                    </thead>
                    <tbody>
                      {movHistory.items.map((mv) => (
                        <tr key={mv.movement_id} className="border-b border-inherit/50">
                          <td className="py-1.5 pr-3">{mv.step}</td>
                          <td className="py-1.5 pr-3 font-mono">
                            ({mv.previous_position[0]},{mv.previous_position[1]}) → ({mv.new_position[0]},{mv.new_position[1]})
                          </td>
                          <td className="py-1.5 pr-3">{mv.target_agent_id ? `#${mv.target_agent_id}` : '—'}</td>
                          <td className="text-muted py-1.5">{translateMovementReason(mv.movement_reason)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Agent Resources Chart over interaction steps */}
            {detail.interaction_history.length > 0 && (
              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-3 text-sm font-semibold">Tài nguyên của tác tử qua các lượt tương tác</h4>
                <div className="h-48 w-full">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={detail.interaction_history}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
                      <XAxis dataKey="step" tick={{ fontSize: 11, fill: '#94A3B8' }} />
                      <YAxis tick={{ fontSize: 11, fill: '#94A3B8' }} width={42} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#0F172A',
                          borderColor: '#334155',
                          borderRadius: '8px',
                          fontSize: '12px',
                        }}
                      />
                      <Line
                        type="monotone"
                        dataKey="resources_after"
                        name="Tài nguyên"
                        stroke="#22C55E"
                        strokeWidth={2}
                        dot={false}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              </div>
            )}

            {/* Opponent Memory & Histories */}
            <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-2 text-sm font-semibold">Bộ nhớ đối tác</h4>
                {Object.keys(detail.opponent_memory).length === 0 ? (
                  <p className="text-muted text-xs">{VI.common.noData}</p>
                ) : (
                  <div className="max-h-48 space-y-1 overflow-y-auto text-xs">
                    {Object.entries(detail.opponent_memory).map(([oppId, act]) => (
                      <div key={oppId} className="app-muted flex justify-between rounded border px-2.5 py-1.5">
                        <span>Tác tử #{oppId}</span>
                        <strong>{translateAction(act)}</strong>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <div className="app-surface rounded-xl border p-4 shadow-sm">
                <h4 className="mb-2 text-sm font-semibold">Lịch sử trao đổi tài nguyên</h4>
                {detail.transaction_history.length === 0 ? (
                  <p className="text-muted text-xs">{VI.common.noData}</p>
                ) : (
                  <div className="max-h-48 space-y-1 overflow-y-auto text-xs">
                    {[...detail.transaction_history].reverse().slice(0, 15).map((tx) => (
                      <div key={tx.transaction_id} className="app-muted rounded border px-2.5 py-1.5">
                        <div className="flex justify-between font-medium">
                          <span>
                            Bước {tx.step}: #{tx.donor_id} → #{tx.receiver_id}
                          </span>
                          <span>{formatNumber(tx.transfer_amount)}</span>
                        </div>
                        <div className="text-muted text-[11px]">{translateTxStatus(tx.status)}</div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>

            <div className="app-surface rounded-xl border p-4 shadow-sm">
              <h4 className="mb-2 text-sm font-semibold">Lịch sử tương tác gần đây</h4>
              {detail.interaction_history.length === 0 ? (
                <p className="text-muted text-xs">{VI.common.noData}</p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead className="text-muted border-b border-inherit">
                      <tr>
                        <th className="py-2 pr-3">Bước</th>
                        <th className="py-2 pr-3">Đối tác</th>
                        <th className="py-2 pr-3">Hành động</th>
                        <th className="py-2 pr-3">Đối phương</th>
                        <th className="py-2 pr-3">Điểm lợi ích</th>
                        <th className="py-2">Lý do</th>
                      </tr>
                    </thead>
                    <tbody>
                      {[...detail.interaction_history].reverse().slice(0, 15).map((h, i) => (
                        <tr key={`${h.step}-${i}`} className="border-b border-inherit/50">
                          <td className="py-1.5 pr-3">{h.step}</td>
                          <td className="py-1.5 pr-3">#{h.opponent_id}</td>
                          <td className="py-1.5 pr-3">{translateAction(h.own_action)}</td>
                          <td className="py-1.5 pr-3">{translateAction(h.opponent_action)}</td>
                          <td className="py-1.5 pr-3">{formatNumber(h.payoff)}</td>
                          <td className="text-muted py-1.5">{translateReason(h.reason)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          </>
        )}
      </div>
    </div>
  )
}
