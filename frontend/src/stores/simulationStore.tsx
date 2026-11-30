import React, { createContext, useCallback, useContext, useEffect, useRef, useState } from 'react'
import { api } from '../services/api'
import type { SimulationConfig, SimulationSnapshot } from '../types/simulation'

export type WsStatus = 'connected' | 'reconnecting' | 'disconnected'

interface ToastMessage {
  id: number
  text: string
  type: 'success' | 'error' | 'warning' | 'info'
}

interface SimulationContextValue {
  snapshot: SimulationSnapshot | null
  wsStatus: WsStatus
  theme: 'dark' | 'light'
  toggleTheme: () => void
  selectedAgentId: number | null
  setSelectedAgentId: (id: number | null) => void
  vizMode: 'strategy' | 'resource_status'
  setVizMode: (mode: 'strategy' | 'resource_status') => void
  toast: ToastMessage | null
  showToast: (text: string, type?: ToastMessage['type']) => void
  refreshSnapshot: () => Promise<void>
  initializeSimulation: (config: SimulationConfig) => Promise<boolean>
  startSimulation: () => Promise<void>
  pauseSimulation: () => Promise<void>
  resumeSimulation: () => Promise<void>
  stepSimulation: () => Promise<void>
  stopSimulation: () => Promise<void>
  resetSimulation: () => Promise<void>
  updateSpeed: (speedMs: number) => Promise<void>
}

const SimulationContext = createContext<SimulationContextValue | null>(null)

export function SimulationProvider({ children }: { children: React.ReactNode }) {
  const [snapshot, setSnapshot] = useState<SimulationSnapshot | null>(null)
  const [wsStatus, setWsStatus] = useState<WsStatus>('reconnecting')
  const [theme, setTheme] = useState<'dark' | 'light'>(() => {
    const saved = localStorage.getItem('abm-theme')
    return saved === 'light' ? 'light' : 'dark'
  })
  const [selectedAgentId, setSelectedAgentId] = useState<number | null>(null)
  const [vizMode, setVizMode] = useState<'strategy' | 'resource_status'>('strategy')
  const [toast, setToast] = useState<ToastMessage | null>(null)

  const lastSessionRef = useRef<{ simId: string; step: number } | null>(null)

  useEffect(() => {
    const root = document.documentElement
    if (theme === 'dark') {
      root.classList.add('dark')
    } else {
      root.classList.remove('dark')
    }
    localStorage.setItem('abm-theme', theme)
  }, [theme])

  const toggleTheme = useCallback(() => {
    setTheme((prev) => (prev === 'dark' ? 'light' : 'dark'))
  }, [])

  const showToast = useCallback((text: string, type: ToastMessage['type'] = 'info') => {
    const id = Date.now()
    setToast({ id, text, type })
    setTimeout(() => {
      setToast((curr) => (curr?.id === id ? null : curr))
    }, 4500)
  }, [])

  const applySnapshot = useCallback((incoming: SimulationSnapshot, force = false) => {
    const prev = lastSessionRef.current
    if (!force && prev && prev.simId === incoming.simulation_id && incoming.step < prev.step) {
      return
    }
    lastSessionRef.current = { simId: incoming.simulation_id, step: incoming.step }
    setSnapshot(incoming)
    setSelectedAgentId((curr) => {
      if (curr !== null && incoming.agents.some((a) => a.agent_id === curr)) {
        return curr
      }
      return incoming.agents[0]?.agent_id ?? null
    })
  }, [])

  const refreshSnapshot = useCallback(async () => {
    try {
      const data = await api.getState()
      applySnapshot(data, true)
    } catch {
      // handled by ws status
    }
  }, [applySnapshot])

  useEffect(() => {
    let ws: WebSocket | null = null
    let reconnectTimer: number | null = null
    let disposed = false

    const connect = () => {
      if (disposed) return
      const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
      const wsUrl = `${protocol}//${window.location.host}/ws/simulation`
      ws = new WebSocket(wsUrl)

      ws.onopen = () => {
        if (!disposed) {
          setWsStatus('connected')
        }
      }

      ws.onmessage = (event) => {
        try {
          const msg = JSON.parse(event.data)
          if (msg?.data) {
            const isResetOrInit =
              msg.type === 'initialized' || msg.type === 'reset' || msg.type === 'snapshot'
            applySnapshot(msg.data as SimulationSnapshot, isResetOrInit)
          }
        } catch {
          // ignore malformed frames
        }
      }

      ws.onclose = () => {
        if (disposed) return
        setWsStatus('reconnecting')
        reconnectTimer = window.setTimeout(connect, 1500)
      }

      ws.onerror = () => {
        ws?.close()
      }
    }

    refreshSnapshot()
    connect()

    return () => {
      disposed = true
      if (reconnectTimer !== null) window.clearTimeout(reconnectTimer)
      ws?.close()
    }
  }, [applySnapshot, refreshSnapshot])

  const initializeSimulation = useCallback(
    async (config: SimulationConfig) => {
      try {
        const snap = await api.initialize(config)
        applySnapshot(snap, true)
        showToast(`Đã khởi tạo mô phỏng với ${snap.agents.length} tác tử.`, 'success')
        return true
      } catch (err) {
        showToast(err instanceof Error ? err.message : 'Lỗi khởi tạo mô phỏng.', 'error')
        return false
      }
    },
    [applySnapshot, showToast],
  )

  const startSimulation = useCallback(async () => {
    try {
      await api.start()
      showToast('Mô phỏng đã bắt đầu chạy.', 'info')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Không thể bắt đầu mô phỏng.', 'error')
    }
  }, [showToast])

  const pauseSimulation = useCallback(async () => {
    try {
      await api.pause()
      showToast('Mô phỏng đã tạm dừng.', 'info')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Không thể tạm dừng.', 'error')
    }
  }, [showToast])

  const resumeSimulation = useCallback(async () => {
    try {
      await api.resume()
      showToast('Mô phỏng đã tiếp tục.', 'info')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Không thể tiếp tục.', 'error')
    }
  }, [showToast])

  const stepSimulation = useCallback(async () => {
    try {
      const snap = await api.step()
      applySnapshot(snap, true)
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Lỗi chạy bước mô phỏng.', 'error')
    }
  }, [applySnapshot, showToast])

  const stopSimulation = useCallback(async () => {
    try {
      await api.stop()
      await refreshSnapshot()
      showToast('Đã dừng mô phỏng.', 'warning')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Không thể dừng mô phỏng.', 'error')
    }
  }, [refreshSnapshot, showToast])

  const resetSimulation = useCallback(async () => {
    try {
      const snap = await api.reset()
      applySnapshot(snap, true)
      showToast('Đã đặt lại mô phỏng về bước 0.', 'info')
    } catch (err) {
      showToast(err instanceof Error ? err.message : 'Không thể đặt lại.', 'error')
    }
  }, [applySnapshot, showToast])

  const updateSpeed = useCallback(async (speedMs: number) => {
    try {
      await api.setSpeed(speedMs)
    } catch {
      // ignore transient error
    }
  }, [])

  return (
    <SimulationContext.Provider
      value={{
        snapshot,
        wsStatus,
        theme,
        toggleTheme,
        selectedAgentId,
        setSelectedAgentId,
        vizMode,
        setVizMode,
        toast,
        showToast,
        refreshSnapshot,
        initializeSimulation,
        startSimulation,
        pauseSimulation,
        resumeSimulation,
        stepSimulation,
        stopSimulation,
        resetSimulation,
        updateSpeed,
      }}
    >
      {children}
    </SimulationContext.Provider>
  )
}

export function useSimulation() {
  const ctx = useContext(SimulationContext)
  if (!ctx) throw new Error('useSimulation must be used inside SimulationProvider')
  return ctx
}
