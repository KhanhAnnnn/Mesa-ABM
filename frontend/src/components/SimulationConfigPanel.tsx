import { useEffect, useState } from 'react'
import { ChevronDown, ChevronUp, Lock, RotateCcw } from 'lucide-react'
import { VI, formatInteger } from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'
import type { SimulationConfig } from '../types/simulation'

interface SimulationConfigPanelProps {
  collapsible?: boolean
}

export function SimulationConfigPanel({ collapsible = true }: SimulationConfigPanelProps) {
  const { snapshot, initializeSimulation, showToast } = useSimulation()
  const [collapsed, setCollapsed] = useState(false)
  const [draft, setDraft] = useState<SimulationConfig | null>(null)

  useEffect(() => {
    if (snapshot?.config && !draft) {
      setDraft(snapshot.config)
    }
  }, [snapshot, draft])

  if (!draft || !snapshot) {
    return (
      <div className="app-surface rounded-xl border p-4 text-sm">{VI.common.loading}</div>
    )
  }

  const isRunning = snapshot.status === 'running'
  const ratioSum =
    Number(draft.cooperator_ratio) +
    Number(draft.defector_ratio) +
    Number(draft.tit_for_tat_ratio) +
    Number(draft.random_ratio)

  const hasDiff =
    JSON.stringify(draft) !== JSON.stringify(snapshot.config) ||
    draft.num_agents !== snapshot.agents.length

  const updateField = <K extends keyof SimulationConfig>(key: K, value: SimulationConfig[K]) => {
    setDraft((prev) => (prev ? { ...prev, [key]: value } : prev))
  }

  const handleRestoreDefaults = async () => {
    try {
      const def = await api.getDefaultConfig()
      setDraft(def)
      await initializeSimulation(def)
      showToast('Đã khôi phục toàn bộ thông số mặc định.', 'info')
    } catch {
      showToast('Không thể khôi phục thông số mặc định.', 'error')
    }
  }

  return (
    <div className="app-surface rounded-xl border p-4 shadow-sm">
      <div className="flex items-center justify-between gap-2">
        <div>
          <h3 className="text-sm font-semibold">{VI.config.title}</h3>
          <p className="text-muted text-xs">
            {VI.config.activeLabel}: <strong>{formatInteger(snapshot.agents.length)}</strong> tác tử
          </p>
        </div>
        {collapsible && (
          <button
            type="button"
            onClick={() => setCollapsed((c) => !c)}
            className="app-muted rounded-lg border p-1.5 hover:opacity-80"
          >
            {collapsed ? <ChevronDown size={16} /> : <ChevronUp size={16} />}
          </button>
        )}
      </div>

      {!collapsed && (
        <div className="mt-4 space-y-4">
          {isRunning && (
            <div className="flex items-center gap-2 rounded-lg border border-blue-500/30 bg-blue-500/10 px-3 py-2 text-xs text-blue-300">
              <Lock size={14} className="shrink-0" />
              <span>{VI.config.lockedNotice}</span>
            </div>
          )}

          {!isRunning && hasDiff && (
            <div className="rounded-lg border border-amber-500/30 bg-amber-500/10 px-3 py-2 text-xs text-amber-300">
              {VI.config.pendingWarning}
            </div>
          )}

          <div className="grid grid-cols-2 gap-2.5 text-xs">
            <label className="space-y-1">
              <span className="text-muted block">{VI.config.numAgents}</span>
              <input
                type="number"
                min={1}
                value={draft.num_agents}
                disabled={isRunning}
                onChange={(e) => updateField('num_agents', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.steps}</span>
              <input
                type="number"
                min={1}
                value={draft.simulation_steps}
                disabled={isRunning}
                onChange={(e) => updateField('simulation_steps', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.gridWidth}</span>
              <input
                type="number"
                min={2}
                value={draft.grid_width}
                disabled={isRunning}
                onChange={(e) => updateField('grid_width', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.gridHeight}</span>
              <input
                type="number"
                min={2}
                value={draft.grid_height}
                disabled={isRunning}
                onChange={(e) => updateField('grid_height', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.minResources}</span>
              <input
                type="number"
                min={0}
                value={draft.min_initial_resources}
                disabled={isRunning}
                onChange={(e) => updateField('min_initial_resources', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.maxResources}</span>
              <input
                type="number"
                min={0}
                value={draft.max_initial_resources}
                disabled={isRunning}
                onChange={(e) => updateField('max_initial_resources', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.threshold}</span>
              <input
                type="number"
                min={0}
                value={draft.resource_threshold}
                disabled={isRunning}
                onChange={(e) => updateField('resource_threshold', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.maxTransfer}</span>
              <input
                type="number"
                min={0.1}
                step={0.5}
                value={draft.max_transfer_amount}
                disabled={isRunning}
                onChange={(e) => updateField('max_transfer_amount', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.radius}</span>
              <input
                type="number"
                min={1}
                value={draft.neighborhood_radius}
                disabled={isRunning}
                onChange={(e) => updateField('neighborhood_radius', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="space-y-1">
              <span className="text-muted block">{VI.config.seed}</span>
              <input
                type="number"
                value={draft.random_seed}
                disabled={isRunning}
                onChange={(e) => updateField('random_seed', Number(e.target.value))}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              />
            </label>

            <label className="col-span-2 space-y-1">
              <span className="text-muted block">{VI.config.neighborhoodType}</span>
              <select
                value={draft.neighborhood_type}
                disabled={isRunning}
                onChange={(e) => updateField('neighborhood_type', e.target.value)}
                className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
              >
                <option value="moore">{VI.config.moore}</option>
                <option value="von_neumann">{VI.config.vonNeumann}</option>
              </select>
            </label>
          </div>

          {/* Strategy Distribution */}
          <div className="border-t border-inherit pt-3">
            <div className="mb-2 flex items-center justify-between text-xs">
              <span className="font-semibold">Phân bổ chiến lược</span>
              <span
                className={`font-semibold ${
                  Math.abs(ratioSum - 100) < 0.01 ? 'text-emerald-400' : 'text-red-400'
                }`}
              >
                Tổng: {ratioSum}%
              </span>
            </div>
            <div className="grid grid-cols-2 gap-2.5 text-xs">
              <label className="space-y-1">
                <span className="text-muted block">{VI.config.cooperatorRatio}</span>
                <input
                  type="number"
                  min={0}
                  max={100}
                  value={draft.cooperator_ratio}
                  disabled={isRunning}
                  onChange={(e) => updateField('cooperator_ratio', Number(e.target.value))}
                  className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
                />
              </label>
              <label className="space-y-1">
                <span className="text-muted block">{VI.config.defectorRatio}</span>
                <input
                  type="number"
                  min={0}
                  max={100}
                  value={draft.defector_ratio}
                  disabled={isRunning}
                  onChange={(e) => updateField('defector_ratio', Number(e.target.value))}
                  className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
                />
              </label>
              <label className="space-y-1">
                <span className="text-muted block">{VI.config.tftRatio}</span>
                <input
                  type="number"
                  min={0}
                  max={100}
                  value={draft.tit_for_tat_ratio}
                  disabled={isRunning}
                  onChange={(e) => updateField('tit_for_tat_ratio', Number(e.target.value))}
                  className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
                />
              </label>
              <label className="space-y-1">
                <span className="text-muted block">{VI.config.randomRatio}</span>
                <input
                  type="number"
                  min={0}
                  max={100}
                  value={draft.random_ratio}
                  disabled={isRunning}
                  onChange={(e) => updateField('random_ratio', Number(e.target.value))}
                  className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
                />
              </label>
              <label className="col-span-2 space-y-1">
                <span className="text-muted block">{VI.config.randomProb}</span>
                <input
                  type="number"
                  min={0}
                  max={1}
                  step={0.05}
                  value={draft.random_cooperation_prob}
                  disabled={isRunning}
                  onChange={(e) => updateField('random_cooperation_prob', Number(e.target.value))}
                  className="app-muted w-full rounded-lg border px-2.5 py-1.5 text-sm disabled:opacity-50"
                />
              </label>
            </div>
          </div>

          {/* Payoff Matrix */}
          <div className="border-t border-inherit pt-3">
            <div className="mb-2 text-xs font-semibold">{VI.config.payoffMatrix} (T &gt; R &gt; P &gt; S)</div>
            <div className="grid grid-cols-4 gap-2 text-xs">
              {(['T', 'R', 'P', 'S'] as const).map((k) => (
                <label key={k} className="space-y-1">
                  <span className="text-muted block">{k}</span>
                  <input
                    type="number"
                    step={0.5}
                    value={draft.payoff_matrix[k]}
                    disabled={isRunning}
                    onChange={(e) =>
                      updateField('payoff_matrix', {
                        ...draft.payoff_matrix,
                        [k]: Number(e.target.value),
                      })
                    }
                    className="app-muted w-full rounded-lg border px-2 py-1 text-sm disabled:opacity-50"
                  />
                </label>
              ))}
            </div>
          </div>

          {/* V1.2 Mobility & A* Pathfinding Configuration */}
          <div className="border-t border-inherit pt-3">
            <div className="mb-2 flex items-center justify-between">
              <span className="text-xs font-semibold">Cấu hình tìm kiếm và di chuyển (V1.2)</span>
              <label className="inline-flex cursor-pointer items-center gap-1.5 text-xs">
                <input
                  type="checkbox"
                  checked={Boolean(draft.mobility?.mobility_enabled)}
                  disabled={isRunning}
                  onChange={(e) =>
                    updateField('mobility', {
                      mobility_enabled: e.target.checked,
                      movement_algorithm: draft.mobility?.movement_algorithm ?? 'a_star',
                      movement_eligibility: 'deficient_only',
                      observation_radius: draft.mobility?.observation_radius ?? 3,
                      movement_speed: draft.mobility?.movement_speed ?? 1,
                      movement_neighborhood: draft.mobility?.movement_neighborhood ?? 'same_as_interaction',
                      orthogonal_movement_cost: draft.mobility?.orthogonal_movement_cost ?? 1,
                      diagonal_movement_cost: draft.mobility?.diagonal_movement_cost ?? 1,
                      replanning_mode: draft.mobility?.replanning_mode ?? 'event_driven',
                      exploration_enabled: draft.mobility?.exploration_enabled ?? true,
                      exploration_algorithm: 'random_walk',
                      resource_search_memory: draft.mobility?.resource_search_memory ?? false,
                      failed_request_limit: draft.mobility?.failed_request_limit ?? 3,
                      target_cooldown_steps: draft.mobility?.target_cooldown_steps ?? 10,
                      resource_movement_cost: 0,
                      record_astar_trace: true,
                    })
                  }
                  className="accent-blue-600"
                />
                <span>Cho phép tác tử di chuyển</span>
              </label>
            </div>
            <div className="text-muted mb-2 text-[11px]">
              Đối tượng di chuyển: <strong>Chỉ tác tử thiếu tài nguyên</strong> • Chi phí tài nguyên: <strong>0 đơn vị</strong>
            </div>
            <div className="grid grid-cols-2 gap-2 text-xs">
              <label className="space-y-1">
                <span className="text-muted block">Thuật toán di chuyển</span>
                <select
                  value={draft.mobility?.movement_algorithm ?? 'a_star'}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      movement_algorithm: e.target.value as 'a_star' | 'random_walk',
                    })
                  }
                  className="app-muted w-full rounded-lg border px-2 py-1.5 disabled:opacity-45"
                >
                  <option value="a_star">Tìm đường A*</option>
                  <option value="random_walk">Di chuyển ngẫu nhiên</option>
                </select>
              </label>
              <label className="space-y-1">
                <span className="text-muted block">Bán kính quan sát</span>
                <input
                  type="number"
                  min={1}
                  value={draft.mobility?.observation_radius ?? 3}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      observation_radius: Number(e.target.value),
                    })
                  }
                  className="app-muted w-full rounded-lg border px-2 py-1.5 text-sm disabled:opacity-45"
                />
              </label>
              <label className="space-y-1">
                <span className="text-muted block">Tốc độ di chuyển (ô/bước)</span>
                <input
                  type="number"
                  min={1}
                  value={draft.mobility?.movement_speed ?? 1}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      movement_speed: Number(e.target.value),
                    })
                  }
                  className="app-muted w-full rounded-lg border px-2 py-1.5 text-sm disabled:opacity-45"
                />
              </label>
              <label className="space-y-1">
                <span className="text-muted block">Chế độ lập lại kế hoạch</span>
                <select
                  value={draft.mobility?.replanning_mode ?? 'event_driven'}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      replanning_mode: e.target.value as 'event_driven' | 'every_step',
                    })
                  }
                  className="app-muted w-full rounded-lg border px-2 py-1.5 disabled:opacity-45"
                >
                  <option value="event_driven">Khi đường đi hoặc mục tiêu thay đổi</option>
                  <option value="every_step">Tại mỗi bước mô phỏng</option>
                </select>
              </label>
              <label className="col-span-2 flex items-center gap-2">
                <input
                  type="checkbox"
                  checked={draft.mobility?.exploration_enabled ?? true}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      exploration_enabled: e.target.checked,
                    })
                  }
                  className="accent-blue-600"
                />
                <span>Cho phép khám phá ngẫu nhiên (Random Walk Fallback)</span>
              </label>
              <label className="col-span-2 flex items-center gap-2">
                <input
                  type="checkbox"
                  checked={draft.mobility?.resource_search_memory ?? false}
                  disabled={isRunning || !draft.mobility?.mobility_enabled}
                  onChange={(e) =>
                    updateField('mobility', {
                      ...(draft.mobility!),
                      resource_search_memory: e.target.checked,
                    })
                  }
                  className="accent-blue-600"
                />
                <span>Bật bộ nhớ tìm kiếm tài nguyên</span>
              </label>
              {draft.mobility?.resource_search_memory && (
                <>
                  <label className="space-y-1">
                    <span className="text-muted block">Số lần từ chối tối đa</span>
                    <input
                      type="number"
                      min={1}
                      value={draft.mobility.failed_request_limit}
                      disabled={isRunning || !draft.mobility.mobility_enabled}
                      onChange={(e) =>
                        updateField('mobility', {
                          ...draft.mobility!,
                          failed_request_limit: Number(e.target.value),
                        })
                      }
                      className="app-muted w-full rounded-lg border px-2 py-1 text-sm disabled:opacity-45"
                    />
                  </label>
                  <label className="space-y-1">
                    <span className="text-muted block">Thời gian tạm tránh (bước)</span>
                    <input
                      type="number"
                      min={1}
                      value={draft.mobility.target_cooldown_steps}
                      disabled={isRunning || !draft.mobility.mobility_enabled}
                      onChange={(e) =>
                        updateField('mobility', {
                          ...draft.mobility!,
                          target_cooldown_steps: Number(e.target.value),
                        })
                      }
                      className="app-muted w-full rounded-lg border px-2 py-1 text-sm disabled:opacity-45"
                    />
                  </label>
                </>
              )}
            </div>
          </div>

          <div className="flex flex-wrap gap-2 pt-2">
            <button
              type="button"
              disabled={isRunning}
              onClick={() => initializeSimulation(draft)}
              className="flex-1 rounded-lg bg-blue-600 px-3 py-2 text-xs font-semibold text-white hover:bg-blue-500 disabled:opacity-50"
            >
              {VI.buttons.initialize} ({formatInteger(draft.num_agents)} tác tử)
            </button>
            <button
              type="button"
              disabled={isRunning}
              onClick={handleRestoreDefaults}
              className="app-muted inline-flex items-center gap-1 rounded-lg border px-3 py-2 text-xs font-medium hover:opacity-80 disabled:opacity-50"
              title={VI.buttons.resetDefaults}
            >
              <RotateCcw size={13} />
              Mặc định
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
