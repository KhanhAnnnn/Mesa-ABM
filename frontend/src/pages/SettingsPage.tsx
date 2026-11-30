import { Download, Moon, Sun } from 'lucide-react'
import { SimulationConfigPanel } from '../components/SimulationConfigPanel'
import { api } from '../services/api'
import { useSimulation } from '../stores/simulationStore'

export function SettingsPage() {
  const { theme, toggleTheme } = useSimulation()

  return (
    <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
      <div className="space-y-4">
        <div className="app-surface rounded-xl border p-5 shadow-sm">
          <h3 className="mb-3 text-base font-semibold">Giao diện & Hiển thị</h3>
          <div className="flex items-center justify-between text-sm">
            <span>Chế độ màu sắc giao diện</span>
            <button
              type="button"
              onClick={toggleTheme}
              className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2 text-xs font-semibold hover:opacity-80"
            >
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              {theme === 'dark' ? 'Chuyển sang Giao diện sáng' : 'Chuyển sang Giao diện tối'}
            </button>
          </div>
        </div>

        <div className="app-surface rounded-xl border p-5 shadow-sm">
          <h3 className="mb-3 text-base font-semibold">Xuất dữ liệu nghiên cứu (CSV / JSON)</h3>
          <div className="grid grid-cols-1 gap-2.5 sm:grid-cols-2 text-xs">
            <a href={api.downloadUrl('metrics')} download className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2.5 font-medium hover:opacity-80">
              <Download size={14} /> Chỉ số hệ thống (CSV)
            </a>
            <a href={api.downloadUrl('agents')} download className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2.5 font-medium hover:opacity-80">
              <Download size={14} /> Chỉ số tác tử (CSV)
            </a>
            <a href={api.downloadUrl('interactions')} download className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2.5 font-medium hover:opacity-80">
              <Download size={14} /> Nhật ký tương tác (CSV)
            </a>
            <a href={api.downloadUrl('transactions')} download className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2.5 font-medium hover:opacity-80">
              <Download size={14} /> Nhật ký trao đổi (CSV)
            </a>
            <a href={api.downloadUrl('config')} download className="app-muted inline-flex items-center gap-2 rounded-lg border px-3 py-2.5 font-medium hover:opacity-80 sm:col-span-2">
              <Download size={14} /> Cấu hình mô phỏng hiện tại (JSON)
            </a>
          </div>
        </div>
      </div>

      <SimulationConfigPanel collapsible={false} />
    </div>
  )
}
