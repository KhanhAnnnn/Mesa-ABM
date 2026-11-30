import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { Download, FlaskConical, Play } from 'lucide-react'
import {
  VI,
  formatInteger,
  formatNumber,
  formatPercent,
  translateScenario,
  translateStatus,
} from '../localization/vi'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'

export function ExperimentLabPage() {
  const { snapshot, showToast } = useSimulation()
  const [scenarioKey, setScenarioKey] = useState('mixed_strategies')
  const [expName, setExpName] = useState(translateScenario('mixed_strategies'))
  const [numRuns, setNumRuns] = useState(10)
  const [running, setRunning] = useState(false)

  const { data: presetsData } = useQuery({
    queryKey: ['presets'],
    queryFn: api.getPresets,
  })

  const { data: expData, refetch } = useQuery({
    queryKey: ['experiments'],
    queryFn: api.listExperiments,
  })

  const presets = presetsData?.presets ?? {}

  const buildConfigForScenario = () => {
    if (!snapshot) return undefined
    const base = { ...snapshot.config }
    if (scenarioKey !== 'custom_scenario' && presets[scenarioKey]) {
      const p = presets[scenarioKey]
      base.cooperator_ratio = p.cooperator_ratio
      base.defector_ratio = p.defector_ratio
      base.tit_for_tat_ratio = p.tit_for_tat_ratio
      base.random_ratio = p.random_ratio
    }
    return base
  }

  const handleRunSingle = async () => {
    setRunning(true)
    try {
      await api.runExperiment({
        experiment_name: expName,
        scenario_key: scenarioKey,
        config: buildConfigForScenario(),
      })
      await refetch()
      showToast(`Đã hoàn thành thí nghiệm "${expName}".`, 'success')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Lỗi chạy thí nghiệm.', 'error')
    } finally {
      setRunning(false)
    }
  }

  const handleRunBatch = async () => {
    setRunning(true)
    try {
      await api.runBatch({
        experiment_name: expName,
        scenario_key: scenarioKey,
        num_runs: numRuns,
        config: buildConfigForScenario(),
      })
      await refetch()
      showToast(`Đã hoàn thành thí nghiệm hàng loạt "${expName}" (${numRuns} lần chạy).`, 'success')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Lỗi chạy thí nghiệm hàng loạt.', 'error')
    } finally {
      setRunning(false)
    }
  }

  const handleRunAllPresets = async () => {
    setRunning(true)
    try {
      await api.runAllPresets({
        num_runs: numRuns,
        base_config: snapshot?.config,
      })
      await refetch()
      showToast(`Đã chạy xong toàn bộ 6 kịch bản mẫu (${numRuns} lần/kịch bản).`, 'success')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Lỗi chạy bộ kịch bản mẫu.', 'error')
    } finally {
      setRunning(false)
    }
  }

  const handleRunMobilityComparison = async () => {
    setRunning(true)
    try {
      await api.runMobilityComparison({
        num_runs: Math.min(numRuns, 10),
        base_config: snapshot?.config,
      })
      await refetch()
      showToast(`Đã chạy xong đối chứng 6 kịch bản Di chuyển A–F.`, 'success')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Lỗi chạy đối chứng Di chuyển.', 'error')
    } finally {
      setRunning(false)
    }
  }

  const runs = expData?.runs ?? []

  return (
    <div className="space-y-5">
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <div className="mb-3 flex items-center gap-2">
          <FlaskConical size={18} className="text-blue-500" />
          <h3 className="text-base font-semibold">Phòng thí nghiệm mô phỏng</h3>
        </div>
        <div className="mb-4 rounded-lg border border-amber-500/30 bg-amber-500/10 px-3.5 py-2.5 text-xs text-amber-300">
          Lưu ý khoa học: Các thí nghiệm chạy độc lập hoàn toàn, không làm thay đổi trạng thái phiên mô phỏng chính.
          Không kết luận một chiến lược tốt nhất chỉ dựa trên một lần chạy đơn lẻ.
        </div>

        <div className="grid grid-cols-1 gap-3 text-xs md:grid-cols-3">
          <label className="space-y-1">
            <span className="text-muted block">Kịch bản mẫu</span>
            <select
              value={scenarioKey}
              onChange={(e) => {
                setScenarioKey(e.target.value)
                setExpName(translateScenario(e.target.value))
              }}
              className="app-muted w-full rounded-lg border px-3 py-2 text-sm"
            >
              {Object.keys(presets).map((k) => (
                <option key={k} value={k}>
                  {translateScenario(k)}
                </option>
              ))}
              <option value="custom_scenario">{translateScenario('custom_scenario')}</option>
            </select>
          </label>

          <label className="space-y-1">
            <span className="text-muted block">Tên thí nghiệm</span>
            <input
              type="text"
              value={expName}
              onChange={(e) => setExpName(e.target.value)}
              className="app-muted w-full rounded-lg border px-3 py-2 text-sm"
            />
          </label>

          <label className="space-y-1">
            <span className="text-muted block">Số lần chạy lặp lại (Batch)</span>
            <input
              type="number"
              min={1}
              max={100}
              value={numRuns}
              onChange={(e) => setNumRuns(Math.max(1, Number(e.target.value)))}
              className="app-muted w-full rounded-lg border px-3 py-2 text-sm"
            />
          </label>
        </div>

        <div className="mt-4 flex flex-wrap gap-2.5">
          <button
            type="button"
            disabled={running}
            onClick={handleRunSingle}
            className="inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-blue-500 disabled:opacity-50"
          >
            <Play size={14} /> {running ? 'Đang chạy...' : VI.buttons.runExperiment}
          </button>
          <button
            type="button"
            disabled={running}
            onClick={handleRunBatch}
            className="inline-flex items-center gap-1.5 rounded-lg bg-emerald-600 px-3.5 py-2 text-xs font-semibold text-white hover:bg-emerald-500 disabled:opacity-50"
          >
            <Play size={14} /> {VI.buttons.runBatch}
          </button>
          <button
            type="button"
            disabled={running}
            onClick={handleRunAllPresets}
            className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-3.5 py-2 text-xs font-semibold hover:opacity-80 disabled:opacity-50"
          >
            {VI.buttons.runAllPresets}
          </button>
          <button
            type="button"
            disabled={running}
            onClick={handleRunMobilityComparison}
            className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-3.5 py-2 text-xs font-semibold text-blue-400 hover:opacity-80 disabled:opacity-50"
          >
            Đối chứng 6 kịch bản Di chuyển (A–F)
          </button>
          <a
            href={api.downloadUrl('metrics')}
            download
            className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-3.5 py-2 text-xs font-medium hover:opacity-80"
          >
            <Download size={14} /> Xuất chỉ số CSV
          </a>
        </div>
      </div>

      {/* Experiment History */}
      <div className="app-surface rounded-xl border p-5 shadow-sm">
        <h3 className="mb-3 text-base font-semibold">Lịch sử thí nghiệm ({runs.length})</h3>
        {runs.length === 0 ? (
          <p className="text-muted text-sm">{VI.common.noData}</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="text-muted border-b border-inherit">
                <tr>
                  <th className="py-2 pr-3">Mã</th>
                  <th className="py-2 pr-3">Tên thí nghiệm</th>
                  <th className="py-2 pr-3">Hạt giống</th>
                  <th className="py-2 pr-3">Tỷ lệ hợp tác</th>
                  <th className="py-2 pr-3">Hệ số Gini</th>
                  <th className="py-2 pr-3">Tỷ lệ đủ TN</th>
                  <th className="py-2 pr-3">Lợi ích TB</th>
                  <th className="py-2 pr-3">Thời gian (giây)</th>
                  <th className="py-2">Trạng thái</th>
                </tr>
              </thead>
              <tbody>
                {runs.slice(0, 30).map((r) => (
                  <tr key={r.experiment_id} className="border-b border-inherit/50">
                    <td className="py-2 pr-3 font-mono">{r.experiment_id}</td>
                    <td className="py-2 pr-3 font-medium">{r.experiment_name}</td>
                    <td className="py-2 pr-3">{formatInteger(r.random_seed)}</td>
                    <td className="py-2 pr-3">{formatPercent(r.final_metrics.cooperation_rate)}</td>
                    <td className="py-2 pr-3">{formatNumber(r.final_metrics.gini_coefficient, 4)}</td>
                    <td className="py-2 pr-3">{formatPercent(r.final_metrics.resource_sufficiency_rate)}</td>
                    <td className="py-2 pr-3">{formatNumber(r.final_metrics.average_payoff)}</td>
                    <td className="py-2 pr-3">{formatNumber(r.duration_seconds, 3)}</td>
                    <td className="py-2">{translateStatus(r.execution_status)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  )
}
