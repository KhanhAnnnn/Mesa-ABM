import { useState } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import {
  Activity,
  ArrowLeftRight,
  BookOpen,
  ChevronLeft,
  ChevronRight,
  FlaskConical,
  GitCompare,
  HelpCircle,
  LayoutDashboard,
  Maximize2,
  Minimize2,
  Moon,
  Navigation,
  Network,
  Scale,
  Settings,
  Sun,
  Users,
} from 'lucide-react'
import { VI, formatInteger, translateStatus } from '../localization/vi'
import { useSimulation } from '../stores/simulationStore'

const NAV_ITEMS = [
  { to: '/', label: VI.nav.overview, icon: LayoutDashboard },
  { to: '/simulation', label: VI.nav.simulation, icon: Network },
  { to: '/agents', label: VI.nav.agents, icon: Users },
  { to: '/game-theory', label: VI.nav.gameTheory, icon: Scale },
  { to: '/interactions', label: VI.nav.interactions, icon: BookOpen },
  { to: '/transactions', label: VI.nav.transactions, icon: ArrowLeftRight },
  { to: '/movements', label: VI.nav.movements, icon: Navigation },
  { to: '/experiments', label: VI.nav.experiments, icon: FlaskConical },
  { to: '/experiments/compare', label: VI.nav.compare, icon: GitCompare },
  { to: '/settings', label: VI.nav.settings, icon: Settings },
  { to: '/help', label: VI.nav.help, icon: HelpCircle },
]

export function MainLayout() {
  const [collapsed, setCollapsed] = useState(false)
  const [isFullscreen, setIsFullscreen] = useState(false)
  const location = useLocation()
  const { snapshot, wsStatus, theme, toggleTheme, toast } = useSimulation()

  const activeNav =
    NAV_ITEMS.find((item) => item.to === location.pathname) ?? NAV_ITEMS[0]

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.().catch(() => {})
      setIsFullscreen(true)
    } else {
      document.exitFullscreen?.().catch(() => {})
      setIsFullscreen(false)
    }
  }

  return (
    <div className="flex min-h-screen w-full">
      {/* Left Fixed Collapsible Sidebar */}
      <aside
        className={`app-surface sticky top-0 flex h-screen flex-col border-r transition-all duration-200 ${
          collapsed ? 'w-16' : 'w-64'
        } shrink-0`}
      >
        <div className="flex items-center justify-between border-b border-inherit px-3 py-4">
          {!collapsed && (
            <div className="min-w-0">
              <div className="truncate text-sm font-bold tracking-wide text-blue-500">
                {VI.app.brand}
              </div>
              <div className="text-muted truncate text-xs">{VI.app.subBrand}</div>
            </div>
          )}
          <button
            type="button"
            onClick={() => setCollapsed((c) => !c)}
            className="rounded-lg p-1.5 hover:bg-slate-500/15"
            title={collapsed ? 'Mở rộng thanh bên' : 'Thu gọn thanh bên'}
          >
            {collapsed ? <ChevronRight size={18} /> : <ChevronLeft size={18} />}
          </button>
        </div>

        <nav className="flex-1 space-y-1 overflow-y-auto p-2">
          {NAV_ITEMS.map((item) => {
            const Icon = item.icon
            return (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.to === '/'}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2.5 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-blue-600 text-white shadow-sm'
                      : 'text-muted hover:bg-slate-500/10'
                  }`
                }
                title={item.label}
              >
                <Icon size={18} className="shrink-0" />
                {!collapsed && <span className="truncate">{item.label}</span>}
              </NavLink>
            )
          })}
        </nav>

        {!collapsed && (
          <div className="text-muted border-t border-inherit px-4 py-3 text-xs">
            {VI.app.version} • Mesa ABM
          </div>
        )}
      </aside>

      {/* Main Content Area */}
      <div className="flex min-w-0 flex-1 flex-col">
        {/* Header */}
        <header className="app-surface sticky top-0 z-20 flex flex-wrap items-center justify-between gap-3 border-b px-5 py-3">
          <div className="flex items-center gap-3">
            <Activity size={20} className="text-blue-500" />
            <h1 className="text-base font-semibold md:text-lg">{activeNav.label}</h1>
          </div>

          <div className="flex flex-wrap items-center gap-3 text-xs">
            {/* Backend Connection Status */}
            <span
              className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 font-medium ${
                wsStatus === 'connected'
                  ? 'bg-emerald-500/15 text-emerald-400'
                  : wsStatus === 'reconnecting'
                    ? 'bg-amber-500/15 text-amber-400'
                    : 'bg-red-500/15 text-red-400'
              }`}
            >
              <span
                className={`h-2 w-2 rounded-full ${
                  wsStatus === 'connected'
                    ? 'bg-emerald-400'
                    : wsStatus === 'reconnecting'
                      ? 'bg-amber-400'
                      : 'bg-red-400'
                }`}
              />
              {wsStatus === 'connected'
                ? VI.header.backendConnected
                : wsStatus === 'reconnecting'
                  ? VI.header.backendReconnecting
                  : VI.header.backendDisconnected}
            </span>

            {/* Simulation Status */}
            {snapshot && (
              <>
                <span className="app-muted rounded-full border px-2.5 py-1 font-medium">
                  {translateStatus(snapshot.status)}
                </span>
                <span className="app-muted rounded-full border px-2.5 py-1 font-medium">
                  {VI.header.stepLabel}: {formatInteger(snapshot.step)} /{' '}
                  {formatInteger(snapshot.max_steps)}
                </span>
              </>
            )}

            {/* Theme Toggle */}
            <button
              type="button"
              onClick={toggleTheme}
              className="app-muted inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 font-medium hover:opacity-85"
              title={theme === 'dark' ? VI.header.lightMode : VI.header.darkMode}
            >
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              <span className="hidden sm:inline">
                {theme === 'dark' ? VI.header.lightMode : VI.header.darkMode}
              </span>
            </button>

            {/* Fullscreen Toggle */}
            <button
              type="button"
              onClick={toggleFullscreen}
              className="app-muted rounded-lg border p-1.5 hover:opacity-85"
              title={isFullscreen ? VI.header.exitFullscreen : VI.header.fullscreen}
            >
              {isFullscreen ? <Minimize2 size={15} /> : <Maximize2 size={15} />}
            </button>
          </div>
        </header>

        {/* Toast Notification */}
        {toast && (
          <div className="px-5 pt-3">
            <div
              className={`rounded-lg border px-4 py-2.5 text-sm font-medium ${
                toast.type === 'error'
                  ? 'border-red-500/40 bg-red-500/15 text-red-300'
                  : toast.type === 'warning'
                    ? 'border-amber-500/40 bg-amber-500/15 text-amber-300'
                    : toast.type === 'success'
                      ? 'border-emerald-500/40 bg-emerald-500/15 text-emerald-300'
                      : 'border-blue-500/40 bg-blue-500/15 text-blue-300'
              }`}
            >
              {toast.text}
            </div>
          </div>
        )}

        <main className="min-w-0 flex-1 p-5">
          <Outlet />
        </main>
      </div>
    </div>
  )
}
