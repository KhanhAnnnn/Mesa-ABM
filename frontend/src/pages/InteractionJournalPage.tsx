import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Download, Eye } from 'lucide-react'
import {
  VI,
  formatInteger,
  formatNumber,
  translateAction,
  translateReason,
  translateStrategy,
  translateTxStatus,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'
import type { InteractionRecord } from '../types/simulation'

export function InteractionJournalPage() {
  const { snapshot } = useSimulation()
  const [agentId, setAgentId] = useState('')
  const [strategy, setStrategy] = useState('')
  const [action, setAction] = useState('')
  const [step, setStep] = useState('')
  const [page, setPage] = useState(0)
  const [selected, setSelected] = useState<InteractionRecord | null>(null)
  const limit = 25

  const { data, isLoading } = useQuery({
    queryKey: [
      'interactions',
      snapshot?.simulation_id,
      snapshot?.step,
      agentId,
      strategy,
      action,
      step,
      page,
    ],
    queryFn: () =>
      api.getInteractions({
        agent_id: agentId.trim() ? Number(agentId.trim()) : undefined,
        strategy: strategy || undefined,
        action: action || undefined,
        step: step.trim() ? Number(step.trim()) : undefined,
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
            <select
              value={strategy}
              onChange={(e) => {
                setStrategy(e.target.value)
                setPage(0)
              }}
              className="app-muted rounded-lg border px-2.5 py-1.5"
            >
              <option value="">Tất cả chiến lược</option>
              <option value="always_cooperate">{translateStrategy('always_cooperate')}</option>
              <option value="always_defect">{translateStrategy('always_defect')}</option>
              <option value="tit_for_tat">{translateStrategy('tit_for_tat')}</option>
              <option value="random">{translateStrategy('random')}</option>
            </select>
            <select
              value={action}
              onChange={(e) => {
                setAction(e.target.value)
                setPage(0)
              }}
              className="app-muted rounded-lg border px-2.5 py-1.5"
            >
              <option value="">Tất cả hành động</option>
              <option value="cooperate">{translateAction('cooperate')}</option>
              <option value="defect">{translateAction('defect')}</option>
            </select>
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
            <button
              type="button"
              onClick={() => {
                setAgentId('')
                setStrategy('')
                setAction('')
                setStep('')
                setPage(0)
              }}
              className="app-muted rounded-lg border px-3 py-1.5 font-medium hover:opacity-80"
            >
              {VI.buttons.clearFilters}
            </button>
          </div>

          <a
            href={api.downloadUrl('interactions')}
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
          <p className="text-muted py-6 text-center text-sm">{VI.common.noData}</p>
        ) : (
          <>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead className="text-muted border-b border-inherit">
                  <tr>
                    <th className="py-2 pr-3">Bước</th>
                    <th className="py-2 pr-3">Mã</th>
                    <th className="py-2 pr-3">Tác tử A</th>
                    <th className="py-2 pr-3">Hành động A</th>
                    <th className="py-2 pr-3">Tác tử B</th>
                    <th className="py-2 pr-3">Hành động B</th>
                    <th className="py-2 pr-3">Điểm lợi ích (A / B)</th>
                    <th className="py-2 pr-3">Tài nguyên chuyển</th>
                    <th className="py-2">Chi tiết</th>
                  </tr>
                </thead>
                <tbody>
                  {items.map((r) => (
                    <tr key={r.interaction_id} className="border-b border-inherit/50">
                      <td className="py-2 pr-3">{formatInteger(r.step)}</td>
                      <td className="py-2 pr-3">#{formatInteger(r.interaction_id)}</td>
                      <td className="py-2 pr-3">
                        #{r.agent_a_id} ({translateStrategy(r.strategy_a)})
                      </td>
                      <td className="py-2 pr-3 font-medium">{translateAction(r.action_a)}</td>
                      <td className="py-2 pr-3">
                        #{r.agent_b_id} ({translateStrategy(r.strategy_b)})
                      </td>
                      <td className="py-2 pr-3 font-medium">{translateAction(r.action_b)}</td>
                      <td className="py-2 pr-3">
                        {formatNumber(r.payoff_a)} / {formatNumber(r.payoff_b)}
                      </td>
                      <td className="py-2 pr-3">{formatNumber(r.transferred_resources)}</td>
                      <td className="py-2">
                        <button
                          type="button"
                          onClick={() => setSelected(r)}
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
              <span className="text-muted">
                Tổng cộng {formatInteger(total)} lượt tương tác
              </span>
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
          <div className="app-surface w-full max-w-lg rounded-xl border p-5 shadow-xl">
            <h4 className="text-base font-semibold">
              Chi tiết tương tác #{selected.interaction_id} (Bước {selected.step})
            </h4>
            <div className="mt-3 space-y-2.5 text-xs">
              <div className="app-muted rounded-lg border p-3">
                <div className="font-semibold">
                  Tác tử #{selected.agent_a_id} ({translateStrategy(selected.strategy_a)}) →{' '}
                  {translateAction(selected.action_a)}
                </div>
                <div className="text-muted mt-1">{translateReason(selected.reason_a)}</div>
              </div>
              <div className="app-muted rounded-lg border p-3">
                <div className="font-semibold">
                  Tác tử #{selected.agent_b_id} ({translateStrategy(selected.strategy_b)}) →{' '}
                  {translateAction(selected.action_b)}
                </div>
                <div className="text-muted mt-1">{translateReason(selected.reason_b)}</div>
              </div>
              <div className="text-muted">
                Tài nguyên trao đổi: <strong>{formatNumber(selected.transferred_resources)}</strong> ({translateTxStatus(selected.transaction_status)})
              </div>
            </div>
            <div className="mt-4 text-right">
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
