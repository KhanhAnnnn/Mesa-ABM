import { useQuery } from '@tanstack/react-query'
import {
  Bar,
  BarChart,
  CartesianGrid,
  Legend,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import {
  VI,
  formatInteger,
  formatNumber,
  formatPercent,
  translateScenario,
} from '../localization/vi'
import { api } from '../services/api'

export function ExperimentComparePage() {
  const { data, isLoading } = useQuery({
    queryKey: ['experiments'],
    queryFn: api.listExperiments,
  })

  const batches = data?.batches ?? []

  if (isLoading) {
    return <div className="app-surface rounded-xl border p-8 text-center text-sm">{VI.common.loading}</div>
  }

  if (batches.length === 0) {
    return (
      <div className="app-surface rounded-xl border p-8 text-center text-sm">
        Chưa có thí nghiệm hàng loạt nào. Hãy chạy một hoặc toàn bộ 6 kịch bản mẫu trong trang Phòng thí nghiệm.
      </div>
    )
  }

  const chartData = batches.map((b) => ({
    name: translateScenario(b.scenario_key),
    coopMean: b.cooperation_rate.mean ?? 0,
    giniMean: (b.gini_coefficient.mean ?? 0) * 100,
    suffMean: b.resource_sufficiency_rate.mean ?? 0,
  }))

  return (
    <div className="space-y-5">
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-base font-semibold">So sánh kết quả thí nghiệm hàng loạt (Mean ± Std)</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="text-muted border-b border-inherit">
              <tr>
                <th className="py-2 pr-3">Kịch bản</th>
                <th className="py-2 pr-3">Số lần chạy</th>
                <th className="py-2 pr-3">Tỷ lệ hợp tác</th>
                <th className="py-2 pr-3">Hệ số Gini</th>
                <th className="py-2 pr-3">Tỷ lệ đủ TN</th>
                <th className="py-2 pr-3">Lợi ích TB</th>
                <th className="py-2 pr-3">Tổng TN trao đổi</th>
                <th className="py-2">Số giao dịch</th>
              </tr>
            </thead>
            <tbody>
              {batches.map((b) => (
                <tr key={b.batch_id} className="border-b border-inherit/50">
                  <td className="py-2 pr-3 font-semibold">{translateScenario(b.scenario_key)}</td>
                  <td className="py-2 pr-3">{formatInteger(b.num_runs)}</td>
                  <td className="py-2 pr-3">
                    {formatPercent(b.cooperation_rate.mean)} ± {formatNumber(b.cooperation_rate.std)}
                  </td>
                  <td className="py-2 pr-3">
                    {formatNumber(b.gini_coefficient.mean, 4)} ± {formatNumber(b.gini_coefficient.std, 4)}
                  </td>
                  <td className="py-2 pr-3">{formatPercent(b.resource_sufficiency_rate.mean)}</td>
                  <td className="py-2 pr-3">{formatNumber(b.average_payoff.mean)}</td>
                  <td className="py-2 pr-3">{formatNumber(b.total_transferred_resources.mean)}</td>
                  <td className="py-2">{formatNumber(b.successful_transaction_count.mean, 1)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Min / Max Table */}
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-sm font-semibold">Biên độ Giá trị nhỏ nhất / Giá trị lớn nhất</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead className="text-muted border-b border-inherit">
              <tr>
                <th className="py-2 pr-3">Kịch bản</th>
                <th className="py-2 pr-3">Tỷ lệ hợp tác (Min / Max)</th>
                <th className="py-2 pr-3">Hệ số Gini (Min / Max)</th>
                <th className="py-2">Tỷ lệ đủ tài nguyên (Min / Max)</th>
              </tr>
            </thead>
            <tbody>
              {batches.map((b) => (
                <tr key={b.batch_id} className="border-b border-inherit/50">
                  <td className="py-2 pr-3 font-medium">{translateScenario(b.scenario_key)}</td>
                  <td className="py-2 pr-3">
                    {formatPercent(b.cooperation_rate.min)} / {formatPercent(b.cooperation_rate.max)}
                  </td>
                  <td className="py-2 pr-3">
                    {formatNumber(b.gini_coefficient.min, 4)} / {formatNumber(b.gini_coefficient.max, 4)}
                  </td>
                  <td className="py-2">
                    {formatPercent(b.resource_sufficiency_rate.min)} / {formatPercent(b.resource_sufficiency_rate.max)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Comparison Chart */}
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-sm font-semibold">Biểu đồ so sánh các kịch bản</h3>
        <div className="h-72 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.35} />
              <XAxis dataKey="name" tick={{ fontSize: 11, fill: '#94A3B8' }} />
              <YAxis tick={{ fontSize: 11, fill: '#94A3B8' }} domain={[0, 100]} />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0F172A',
                  borderColor: '#334155',
                  borderRadius: '8px',
                  fontSize: '12px',
                }}
              />
              <Legend wrapperStyle={{ fontSize: '12px' }} />
              <Bar dataKey="coopMean" name="Tỷ lệ hợp tác (%)" fill="#22C55E" radius={[4, 4, 0, 0]} />
              <Bar dataKey="suffMean" name="Tỷ lệ đủ tài nguyên (%)" fill="#2563EB" radius={[4, 4, 0, 0]} />
              <Bar dataKey="giniMean" name="Hệ số Gini (×100)" fill="#EAB308" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  )
}
