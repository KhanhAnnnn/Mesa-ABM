import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Download, Eye } from 'lucide-react'
import {
  VI,
  formatInteger,
  formatNumber,
  translateMovementReason,
  translateMovementStatus,
  translateReplanTrigger,
  translateStrategy,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'
import type { MovementRecord } from '../types/simulation'

export function MovementJournalPage() {
  const { snapshot } = useSimulation()
  const [agentId, setAgentId] = useState('')
  const [step, setStep] = useState('')
  const [algorithm, setAlgorithm] = useState('')
  const [status, setStatus] = useState('')
  const [page, setPage] = useState(0)
  const [selected, setSelected] = useState<MovementRecord | null>(null)
  const limit = 25

  const { data, isLoading } = useQuery({
    queryKey: ['movements', snapshot?.simulation_id, snapshot?.step, agentId, step, algorithm, status, page],
    queryFn: () =>
      api.getMovements({
        agent_id: agentId.trim() ? Number(agentId.trim()) : undefined,
        step: step.trim() ? Number(step.trim()) : undefined,
        algorithm: algorithm || undefined,
        status: status || undefined,
        limit,
        offset: page * limit,
      }),
  })

  const total = data?.total ?? 0
  const items = data?.items ?? []

  return (
    <div className="space-y-4">
      <div className="app-surface rounded-xl border p-4 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2 text-xs">
            <input
              type="number"
              placeholder="Mã tác tử"
              value={agentId}
              onChange={(e) => {
                setAgentId(e.target.value)
                setPage(0)
              }}
              className="app-muted w-28 rounded-lg border px-2.5 py-1.5 text-sm"
            />
            <input
              type="number"
              placeholder="Bước mô phỏng"
              value={step}
              onChange={(e) => {
                setStep(e.target.value)
                setPage(0)
              }}
              className="app-muted w-32 rounded-lg border px-2.5 py-1.5 text-sm"
            />
            <select
              value={algorithm}
              onChange={(e) => {
                setAlgorithm(e.target.value)
                setPage(0)
              }}
              className="app-muted rounded-lg border px-2.5 py-1.5"
            >
              <option value="">Tất cả thuật toán</option>
              <option value="a_star">Tìm đường A*</option>
              <option value="random_walk">Di chuyển ngẫu nhiên</option>
            </select>
            <select
              value={status}
              onChange={(e) => {
                setStatus(e.target.value)
                setPage(0)
              }}
              className="app-muted rounded-lg border px-2.5 py-1.5"
            >
              <option value="">Tất cả trạng thái</option>
              <option value="moving_to_target">{translateMovementStatus('moving_to_target')}</option>
              <option value="in_interaction_range">{translateMovementStatus('in_interaction_range')}</option>
              <option value="exploring">{translateMovementStatus('exploring')}</option>
            </select>
            <button
              type="button"
              onClick={() => {
                setAgentId('')
                setStep('')
                setAlgorithm('')
                setStatus('')
                setPage(0)
              }}
              className="app-muted rounded-lg border px-3 py-1.5 font-medium hover:opacity-80"
            >
              {VI.buttons.clearFilters}
            </button>
          </div>

          <a
            href={api.downloadUrl('movements')}
            download
            className="inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-blue-500"
          >
            <Download size={14} /> {VI.buttons.exportCsv}
          </a>
        </div>
      </div>

      <div className="app-surface rounded-xl border p-4 shadow-sm">
        {isLoading ? (
          <p className="text-muted py-6 text-center text-sm">{VI.common.loading}</p>
        ) : items.length === 0 ? (
          <p className="text-muted py-6 text-center text-sm">
            Chưa có dữ liệu di chuyển. Hãy bật "Cho phép tác tử di chuyển" trong bảng cấu hình.
          </p>
        ) : (
          <>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead className="text-muted border-b border-inherit">
                  <tr>
                    <th className="py-2 pr-3">Bước</th>
                    <th className="py-2 pr-3">Tác tử</th>
                    <th className="py-2 pr-3">Chiến lược</th>
                    <th className="py-2 pr-3">Vị trí cũ</th>
                    <th className="py-2 pr-3">Vị trí mới</th>
                    <th className="py-2 pr-3">Mục tiêu</th>
                    <th className="py-2 pr-3">Thuật toán</th>
                    <th className="py-2 pr-3">Độ dài còn lại</th>
                    <th className="py-2 pr-3">Trạng thái</th>
                    <th className="py-2 pr-3">Lý do di chuyển</th>
                    <th className="py-2">Chi tiết</th>
                  </tr>
                </thead>
                <tbody>
                  {items.map((m) => (
                    <tr key={m.movement_id} className="border-b border-inherit/50">
                      <td className="py-2 pr-3">{formatInteger(m.step)}</td>
                      <td className="py-2 pr-3 font-medium">#{m.agent_id}</td>
                      <td className="py-2 pr-3">{translateStrategy(m.strategy)}</td>
                      <td className="py-2 pr-3 font-mono">({m.previous_position[0]}, {m.previous_position[1]})</td>
                      <td className="py-2 pr-3 font-mono">({m.new_position[0]}, {m.new_position[1]})</td>
                      <td className="py-2 pr-3">{m.target_agent_id ? `#${m.target_agent_id}` : '—'}</td>
                      <td className="py-2 pr-3">{m.movement_algorithm === 'a_star' ? 'Tìm đường A*' : 'Ngẫu nhiên'}</td>
                      <td className="py-2 pr-3">{formatInteger(m.path_length_after)}</td>
                      <td className="py-2 pr-3">{translateMovementStatus(m.movement_status)}</td>
                      <td className="text-muted py-2 pr-3">{translateMovementReason(m.movement_reason)}</td>
                      <td className="py-2">
                        <button
                          type="button"
                          onClick={() => setSelected(m)}
                          className="inline-flex items-center gap-1 text-blue-400 hover:underline"
                        >
                          <Eye size={13} /> Xem
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="mt-3 flex items-center justify-between text-xs">
              <span className="text-muted">Tổng cộng {formatInteger(total)} sự kiện di chuyển</span>
              <div className="flex gap-2">
                <button
                  type="button"
                  disabled={page === 0}
                  onClick={() => setPage((p) => Math.max(0, p - 1))}
                  className="app-muted rounded border px-2.5 py-1 disabled:opacity-40"
                >
                  Trang trước
                </button>
                <button
                  type="button"
                  disabled={(page + 1) * limit >= total}
                  onClick={() => setPage((p) => p + 1)}
                  className="app-muted rounded border px-2.5 py-1 disabled:opacity-40"
                >
                  Trang sau
                </button>
              </div>
            </div>
          </>
        )}
      </div>

      {selected && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4">
          <div className="app-surface w-full max-w-lg rounded-xl border p-5 shadow-xl text-xs space-y-2">
            <h4 className="text-base font-semibold">
              Chi tiết di chuyển #{selected.movement_id} (Bước {selected.step})
            </h4>
            <div>Tác tử: <strong>#{selected.agent_id}</strong> ({translateStrategy(selected.strategy)})</div>
            <div>Tài nguyên trước di chuyển: <strong>{formatNumber(selected.resources_before)}</strong></div>
            <div>Vị trí: ({selected.previous_position[0]}, {selected.previous_position[1]}) → ({selected.new_position[0]}, {selected.new_position[1]})</div>
            <div>Mục tiêu: {selected.target_agent_id ? `#${selected.target_agent_id} (${formatNumber(selected.target_resources)} đơn vị)` : 'Không có'}</div>
            <div>Lý do: {translateMovementReason(selected.movement_reason)}</div>
            <div>Nguyên nhân lập lại kế hoạch: {selected.replanning_trigger ? translateReplanTrigger(selected.replanning_trigger) : 'Không'}</div>
            <div>Số node A* đã khảo sát: {formatInteger(selected.expanded_nodes_count)} • Thời gian: {formatNumber(selected.pathfinding_execution_time * 1000, 4)} ms</div>
            <div className="pt-2 text-right">
              <button
                type="button"
                onClick={() => setSelected(null)}
                className="rounded-lg bg-blue-600 px-4 py-1.5 text-xs font-semibold text-white"
              >
                {VI.buttons.close}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
