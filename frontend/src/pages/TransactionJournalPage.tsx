import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Download } from 'lucide-react'
import {
  VI,
  formatInteger,
  formatNumber,
  translateReason,
  translateStrategy,
  translateTxStatus,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'

export function TransactionJournalPage() {
  const { snapshot } = useSimulation()
  const [agentId, setAgentId] = useState('')
  const [status, setStatus] = useState('')
  const [step, setStep] = useState('')
  const [page, setPage] = useState(0)
  const limit = 25

  const { data, isLoading } = useQuery({
    queryKey: ['transactions', snapshot?.simulation_id, snapshot?.step, agentId, status, step, page],
    queryFn: () =>
      api.getTransactions({
        agent_id: agentId.trim() ? Number(agentId.trim()) : undefined,
        status: status || undefined,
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
              value={status}
              onChange={(e) => {
                setStatus(e.target.value)
                setPage(0)
              }}
              className="app-muted rounded-lg border px-2.5 py-1.5"
            >
              <option value="">Tất cả trạng thái</option>
              <option value="success">{translateTxStatus('success')}</option>
              <option value="skipped">{translateTxStatus('skipped')}</option>
              <option value="failed">{translateTxStatus('failed')}</option>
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
                setStatus('')
                setStep('')
                setPage(0)
              }}
              className="app-muted rounded-lg border px-3 py-1.5 font-medium hover:opacity-80"
            >
              {VI.buttons.clearFilters}
            </button>
          </div>

          <a
            href={api.downloadUrl('transactions')}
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
                    <th className="py-2 pr-3">Mã giao dịch</th>
                    <th className="py-2 pr-3">Bước</th>
                    <th className="py-2 pr-3">Tác tử gửi</th>
                    <th className="py-2 pr-3">Tác tử nhận</th>
                    <th className="py-2 pr-3">Trước giao dịch</th>
                    <th className="py-2 pr-3">Lượng trao đổi</th>
                    <th className="py-2 pr-3">Sau giao dịch</th>
                    <th className="py-2 pr-3">Trạng thái</th>
                    <th className="py-2">Lý do trao đổi</th>
                  </tr>
                </thead>
                <tbody>
                  {items.map((t) => (
                    <tr key={t.transaction_id} className="border-b border-inherit/50">
                      <td className="py-2 pr-3">#{formatInteger(t.transaction_id)}</td>
                      <td className="py-2 pr-3">{formatInteger(t.step)}</td>
                      <td className="py-2 pr-3">
                        #{t.donor_id} ({translateStrategy(t.donor_strategy)})
                      </td>
                      <td className="py-2 pr-3">
                        #{t.receiver_id} ({translateStrategy(t.receiver_strategy)})
                      </td>
                      <td className="py-2 pr-3">
                        {formatNumber(t.donor_resources_before)} / {formatNumber(t.receiver_resources_before)}
                      </td>
                      <td className="py-2 pr-3 font-semibold">{formatNumber(t.transfer_amount)}</td>
                      <td className="py-2 pr-3">
                        {formatNumber(t.donor_resources_after)} / {formatNumber(t.receiver_resources_after)}
                      </td>
                      <td className="py-2 pr-3">
                        <span
                          className={`rounded-full px-2 py-0.5 text-[11px] font-medium ${
                            t.status === 'success'
                              ? 'bg-emerald-500/15 text-emerald-400'
                              : 'bg-slate-500/15 text-slate-400'
                          }`}
                        >
                          {translateTxStatus(t.status)}
                        </span>
                      </td>
                      <td className="text-muted py-2">{translateReason(t.reason)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="mt-3 flex items-center justify-between text-xs">
              <span className="text-muted">Tổng cộng {formatInteger(total)} bản ghi</span>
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
    </div>
  )
}
