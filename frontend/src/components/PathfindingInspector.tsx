import { useQuery } from '@tanstack/react-query'
import { Compass } from 'lucide-react'
import { VI, formatInteger, formatNumber } from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'

export function PathfindingInspector({ agentId }: { agentId: number | null }) {
  const { snapshot } = useSimulation()

  const { data: pathData } = useQuery({
    queryKey: ['agent-path', agentId, snapshot?.simulation_id, snapshot?.step],
    queryFn: () => api.getAgentPath(agentId!),
    enabled: agentId !== null && Boolean(snapshot?.config.mobility?.mobility_enabled),
  })

  if (!snapshot?.config.mobility?.mobility_enabled) {
    return (
      <div className="app-surface rounded-xl border p-4 text-xs">
        <div className="mb-1 flex items-center gap-2 font-semibold text-sm">
          <Compass size={16} className="text-blue-400" />
          Kiểm tra chi tiết thuật toán A*
        </div>
        <p className="text-muted">Chức năng di chuyển (Mobility) đang tắt. Bật di chuyển để xem chi tiết thuật toán A*.</p>
      </div>
    )
  }

  const astar = pathData?.astar

  return (
    <div className="app-surface rounded-xl border p-4 shadow-sm">
      <div className="mb-3 flex items-center gap-2">
        <Compass size={16} className="text-blue-400" />
        <h4 className="text-sm font-semibold">Kiểm tra chi tiết thuật toán A* (Tác tử #{agentId})</h4>
      </div>

      {!astar ? (
        <p className="text-muted text-xs">{VI.common.noData}</p>
      ) : (
        <div className="space-y-3 text-xs">
          <div className="grid grid-cols-2 gap-2.5 sm:grid-cols-4">
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Ô xuất phát</div>
              <div className="font-semibold">({astar.start_position[0]}, {astar.start_position[1]})</div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Ô đích đã chọn</div>
              <div className="font-semibold">
                {astar.goal_position ? `(${astar.goal_position[0]}, ${astar.goal_position[1]})` : VI.common.na}
              </div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Hàm Heuristic</div>
              <div className="font-semibold">
                {astar.heuristic === 'manhattan' ? 'Khoảng cách Manhattan' : 'Khoảng cách Chebyshev'}
              </div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Tổng chi phí đường đi</div>
              <div className="font-semibold">{formatNumber(pathData?.path_cost ?? 0)}</div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Số ô đích hợp lệ</div>
              <div className="font-semibold">{formatInteger(astar.valid_goals.length)}</div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Số node đã khảo sát</div>
              <div className="font-semibold">{formatInteger(astar.expanded_nodes_count)}</div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Ô bị chiếm dụng (cục bộ)</div>
              <div className="font-semibold">{formatInteger(pathData?.occupied_cells.length ?? 0)}</div>
            </div>
            <div className="app-muted rounded-lg border p-2">
              <div className="text-muted">Thời gian tính toán (ms)</div>
              <div className="font-semibold">{formatNumber(astar.execution_time * 1000, 4)}</div>
            </div>
          </div>

          <div className="app-muted rounded-lg border p-2.5">
            <div className="text-muted mb-1 font-medium">Đường đi A* cuối cùng:</div>
            <div className="font-mono text-[11px]">
              {pathData?.planned_path.length
                ? pathData.planned_path.map((c) => `(${c[0]},${c[1]})`).join(' → ')
                : 'Không tìm thấy đường đi'}
            </div>
          </div>

          {astar.node_traces.length > 0 && (
            <div>
              <div className="text-muted mb-1 font-medium">
                Bảng giá trị thực tế g(n), h(n), f(n) (hiển thị tối đa 20 node đầu):
              </div>
              <div className="max-h-48 overflow-y-auto">
                <table className="w-full text-left text-[11px]">
                  <thead className="text-muted border-b border-inherit">
                    <tr>
                      <th className="py-1 pr-2">Tọa độ</th>
                      <th className="py-1 pr-2">g(n)</th>
                      <th className="py-1 pr-2">h(n)</th>
                      <th className="py-1 pr-2">f(n)</th>
                      <th className="py-1">Node cha</th>
                    </tr>
                  </thead>
                  <tbody>
                    {astar.node_traces.slice(0, 20).map((t) => (
                      <tr key={`${t.position[0]}-${t.position[1]}`} className="border-b border-inherit/40">
                        <td className="py-1 pr-2 font-mono">({t.position[0]}, {t.position[1]})</td>
                        <td className="py-1 pr-2">{formatNumber(t.g)}</td>
                        <td className="py-1 pr-2">{formatNumber(t.h)}</td>
                        <td className="py-1 pr-2 font-semibold">{formatNumber(t.f)}</td>
                        <td className="text-muted py-1 font-mono">
                          {t.parent ? `(${t.parent[0]}, ${t.parent[1]})` : '—'}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}
