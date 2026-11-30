import {
  STRATEGY_COLORS,
  VI,
  formatInteger,
  formatNumber,
  translateAction,
  translateReason,
  translateStrategy,
  translateTxStatus,
} from '../localization/vi'
import { useSimulation } from '../stores/simulationStore'
import type { StrategyKey } from '../types/simulation'

const STRATEGY_DESCRIPTIONS: Array<{ key: StrategyKey; desc: string }> = [
  {
    key: 'always_cooperate',
    desc: 'Luôn lựa chọn Hợp tác trong mọi lượt tương tác, bất kể hành động trước đó của đối phương.',
  },
  {
    key: 'always_defect',
    desc: 'Luôn lựa chọn Không hợp tác và từ chối chia sẻ tài nguyên, nhưng vẫn có thể nhận tài nguyên từ tác tử khác (Hưởng lợi mà không đóng góp).',
  },
  {
    key: 'tit_for_tat',
    desc: 'Hợp tác trong lần gặp đầu tiên với mỗi đối tác; các lần sau sao chép đúng hành động gần nhất của đối tác đó dựa trên Bộ nhớ đối tác.',
  },
  {
    key: 'random',
    desc: 'Lựa chọn Hợp tác hoặc Không hợp tác theo xác suất ngẫu nhiên có thể tái lập bằng hạt giống.',
  },
]

export function GameTheoryPage() {
  const { snapshot } = useSimulation()

  if (!snapshot) {
    return <div className="app-surface rounded-xl border p-8 text-center text-sm">{VI.common.loading}</div>
  }

  const pm = snapshot.config.payoff_matrix
  const latest = snapshot.latest_interaction

  return (
    <div className="space-y-5">
      {/* Payoff Matrix + Concepts */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <div className="app-surface rounded-xl border p-5 shadow-sm">
          <h3 className="mb-3 text-base font-semibold">Ma trận lợi ích (Thế lưỡng nan của tù nhân lặp lại)</h3>
          <div className="overflow-x-auto">
            <table className="w-full border-collapse text-center text-sm">
              <thead>
                <tr className="app-muted border-b border-inherit">
                  <th className="p-2.5 text-left">Tác tử A \ Tác tử B</th>
                  <th className="p-2.5 text-emerald-400">Hợp tác</th>
                  <th className="p-2.5 text-red-400">Không hợp tác</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b border-inherit">
                  <td className="p-2.5 text-left font-semibold text-emerald-400">Hợp tác</td>
                  <td className="p-2.5">
                    {formatNumber(pm.R)} / {formatNumber(pm.R)}
                    <div className="text-muted text-[11px]">Phần thưởng (R)</div>
                  </td>
                  <td className="p-2.5">
                    {formatNumber(pm.S)} / {formatNumber(pm.T)}
                    <div className="text-muted text-[11px]">Bị lợi dụng (S) / Cám dỗ (T)</div>
                  </td>
                </tr>
                <tr>
                  <td className="p-2.5 text-left font-semibold text-red-400">Không hợp tác</td>
                  <td className="p-2.5">
                    {formatNumber(pm.T)} / {formatNumber(pm.S)}
                    <div className="text-muted text-[11px]">Cám dỗ (T) / Bị lợi dụng (S)</div>
                  </td>
                  <td className="p-2.5">
                    {formatNumber(pm.P)} / {formatNumber(pm.P)}
                    <div className="text-muted text-[11px]">Cùng không hợp tác (P)</div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div className="mt-3 rounded-lg border border-blue-500/30 bg-blue-500/10 p-3 text-xs text-blue-200">
            <strong>Tách biệt Điểm lợi ích và Tài nguyên:</strong> Điểm lợi ích (Payoff) chỉ dùng để đánh giá
            hiệu quả chiến lược, hoàn toàn không cộng trực tiếp vào tài nguyên thực tế của tác tử.
          </div>
        </div>

        <div className="app-surface space-y-3 rounded-xl border p-5 shadow-sm text-sm">
          <h3 className="text-base font-semibold">Khái niệm cốt lõi</h3>
          <p className="text-muted text-xs leading-relaxed">
            <strong className="text-slate-200">Thế lưỡng nan của tù nhân lặp lại:</strong> Hai tác tử đưa ra
            quyết định đồng thời và độc lập mà không biết trước lựa chọn hiện tại của đối phương. Điều kiện
            toán học <code>T &gt; R &gt; P &gt; S</code> và <code>2R &gt; T + S</code> tạo ra xung đột giữa
            lợi ích cá nhân ngắn hạn và hợp tác dài hạn.
          </p>
          <p className="text-muted text-xs leading-relaxed">
            <strong className="text-slate-200">Hợp tác vs Không hợp tác:</strong> Chọn Hợp tác giúp tác tử
            dư thừa tài nguyên sẵn sàng chia sẻ cho đối tác đang thiếu tài nguyên. Chọn Không hợp tác đồng
            nghĩa với việc từ chối chia sẻ.
          </p>
          <p className="text-muted text-xs leading-relaxed">
            <strong className="text-slate-200">Điểm lợi ích vs Tài nguyên:</strong> Điểm lợi ích đo mức độ
            thành công chiến lược theo ma trận trò chơi, còn Tài nguyên thay đổi dựa trên giao thức trao đổi
            P2P và luôn được bảo toàn trong hệ thống đóng.
          </p>
        </div>
      </div>

      {/* Four Strategies */}
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-base font-semibold">Bốn chiến lược trong phiên bản 1.0</h3>
        <div className="grid grid-cols-1 gap-3 md:grid-cols-2 lg:grid-cols-4">
          {STRATEGY_DESCRIPTIONS.map((s) => (
            <div key={s.key} className="app-muted rounded-lg border p-3.5">
              <div className="flex items-center gap-2 font-semibold text-sm">
                <span
                  className="h-3 w-3 rounded-full"
                  style={{ backgroundColor: STRATEGY_COLORS[s.key] }}
                />
                {translateStrategy(s.key)}
              </div>
              <p className="text-muted mt-2 text-xs leading-relaxed">{s.desc}</p>
            </div>
          ))}
        </div>
      </div>

      {/* Latest Interaction */}
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-base font-semibold">Chi tiết tương tác gần nhất</h3>
        {!latest ? (
          <p className="text-muted text-sm">{VI.common.noData}</p>
        ) : (
          <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
            <div className="app-muted rounded-lg border p-4 text-sm">
              <div className="font-semibold text-blue-400">
                Tác tử #{latest.agent_a_id} — {translateStrategy(latest.strategy_a)}
              </div>
              <div className="mt-2 space-y-1 text-xs">
                <div>Hành động: <strong>{translateAction(latest.action_a)}</strong></div>
                <div>Điểm lợi ích nhận được: <strong>{formatNumber(latest.payoff_a)}</strong></div>
                <div className="text-muted">Lý do: {translateReason(latest.reason_a)}</div>
              </div>
            </div>
            <div className="app-muted rounded-lg border p-4 text-sm">
              <div className="font-semibold text-blue-400">
                Tác tử #{latest.agent_b_id} — {translateStrategy(latest.strategy_b)}
              </div>
              <div className="mt-2 space-y-1 text-xs">
                <div>Hành động: <strong>{translateAction(latest.action_b)}</strong></div>
                <div>Điểm lợi ích nhận được: <strong>{formatNumber(latest.payoff_b)}</strong></div>
                <div className="text-muted">Lý do: {translateReason(latest.reason_b)}</div>
              </div>
            </div>
            <div className="text-muted text-xs md:col-span-2">
              Bước {formatInteger(latest.step)} • Tài nguyên trao đổi:{' '}
              <strong>{formatNumber(latest.transferred_resources)}</strong> {VI.common.unitResource} •
              Kết quả: <strong>{translateTxStatus(latest.transaction_status)}</strong>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
