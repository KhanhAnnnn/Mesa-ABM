import type {
  AgentDetail,
  AgentMobilityDetail,
  AgentObservation,
  AgentPathDetail,
  BatchSummary,
  ExperimentRun,
  InteractionRecord,
  MobilityMetrics,
  MovementRecord,
  NetworkData,
  PayoffMatrix,
  SimulationConfig,
  SimulationSnapshot,
  TransactionRecord,
} from '../types/simulation'

const API_BASE = '/api/v1'

async function requestJson<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${url}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  if (!res.ok) {
    let detail = `Lỗi kết nối máy chủ (${res.status})`
    try {
      const body = await res.json()
      if (body?.detail) detail = String(body.detail)
    } catch {
      // ignore parse failure
    }
    throw new Error(detail)
  }
  return res.json() as Promise<T>
}

export const api = {
  health: () => requestJson<{ status: string; version: string }>('/health'),
  getState: () => requestJson<SimulationSnapshot>('/simulation/state'),
  getDefaultConfig: () => requestJson<SimulationConfig>('/simulation/default-config'),
  initialize: (config: SimulationConfig) =>
    requestJson<SimulationSnapshot>('/simulation/initialize', {
      method: 'POST',
      body: JSON.stringify(config),
    }),
  start: () => requestJson('/simulation/start', { method: 'POST' }),
  pause: () => requestJson('/simulation/pause', { method: 'POST' }),
  resume: () => requestJson('/simulation/resume', { method: 'POST' }),
  step: () => requestJson<SimulationSnapshot>('/simulation/step', { method: 'POST' }),
  stop: () => requestJson('/simulation/stop', { method: 'POST' }),
  reset: () => requestJson<SimulationSnapshot>('/simulation/reset', { method: 'POST' }),
  setSpeed: (speed_ms: number) =>
    requestJson('/simulation/speed', {
      method: 'POST',
      body: JSON.stringify({ speed_ms }),
    }),
  getNetwork: () => requestJson<NetworkData>('/network'),
  getAgentDetail: (agentId: number) => requestJson<AgentDetail>(`/agents/${agentId}`),
  getPayoffMatrix: () => requestJson<PayoffMatrix>('/game-theory/payoff-matrix'),
  getInteractions: (params: {
    agent_id?: number
    strategy?: string
    action?: string
    step?: number
    limit?: number
    offset?: number
  }) => {
    const qs = new URLSearchParams()
    if (params.agent_id !== undefined) qs.set('agent_id', String(params.agent_id))
    if (params.strategy) qs.set('strategy', params.strategy)
    if (params.action) qs.set('action', params.action)
    if (params.step !== undefined) qs.set('step', String(params.step))
    qs.set('limit', String(params.limit ?? 50))
    qs.set('offset', String(params.offset ?? 0))
    return requestJson<{ total: number; limit: number; offset: number; items: InteractionRecord[] }>(
      `/interactions?${qs.toString()}`,
    )
  },
  getTransactions: (params: {
    agent_id?: number
    status?: string
    step?: number
    limit?: number
    offset?: number
  }) => {
    const qs = new URLSearchParams()
    if (params.agent_id !== undefined) qs.set('agent_id', String(params.agent_id))
    if (params.status) qs.set('status', params.status)
    if (params.step !== undefined) qs.set('step', String(params.step))
    qs.set('limit', String(params.limit ?? 50))
    qs.set('offset', String(params.offset ?? 0))
    return requestJson<{ total: number; limit: number; offset: number; items: TransactionRecord[] }>(
      `/transactions?${qs.toString()}`,
    )
  },
  getPresets: () =>
    requestJson<{
      presets: Record<
        string,
        {
          key: string
          cooperator_ratio: number
          defector_ratio: number
          tit_for_tat_ratio: number
          random_ratio: number
        }
      >
    }>('/experiments/presets'),
  listExperiments: () =>
    requestJson<{ runs: ExperimentRun[]; batches: BatchSummary[] }>('/experiments'),
  runExperiment: (payload: {
    experiment_name: string
    scenario_key: string
    config?: SimulationConfig
  }) =>
    requestJson<ExperimentRun>('/experiments/run', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  runBatch: (payload: {
    experiment_name: string
    scenario_key: string
    num_runs: number
    config?: SimulationConfig
  }) =>
    requestJson<BatchSummary>('/experiments/batch', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  runAllPresets: (payload: { num_runs: number; base_config?: SimulationConfig }) =>
    requestJson<{ batches: BatchSummary[] }>('/experiments/run-presets', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  compareExperiments: (batchIds: string[]) =>
    requestJson<{ comparisons: BatchSummary[] }>('/experiments/compare', {
      method: 'POST',
      body: JSON.stringify({ batch_ids: batchIds }),
    }),
  downloadUrl: (path: 'metrics' | 'agents' | 'interactions' | 'transactions' | 'movements' | 'config') =>
    `${API_BASE}/export/${path}`,
  getMobilityMetrics: () => requestJson<MobilityMetrics>('/mobility/metrics'),
  getAgentMobility: (agentId: number) =>
    requestJson<AgentMobilityDetail>(`/agents/${agentId}/mobility`),
  getAgentObservation: (agentId: number) =>
    requestJson<AgentObservation>(`/agents/${agentId}/observation`),
  getAgentPath: (agentId: number) =>
    requestJson<AgentPathDetail>(`/agents/${agentId}/path`),
  getAgentSearchMemory: (agentId: number) =>
    requestJson<{ agent_id: number; enabled: boolean; entries: Record<string, Record<string, number | null>> }>(
      `/agents/${agentId}/search-memory`,
    ),
  getNetworkHistory: () =>
    requestJson<{ history: Array<Record<string, number>> }>('/network/history'),
  getMovements: (params: {
    agent_id?: number
    step?: number
    algorithm?: string
    status?: string
    reason?: string
    limit?: number
    offset?: number
  }) => {
    const qs = new URLSearchParams()
    if (params.agent_id !== undefined) qs.set('agent_id', String(params.agent_id))
    if (params.step !== undefined) qs.set('step', String(params.step))
    if (params.algorithm) qs.set('algorithm', params.algorithm)
    if (params.status) qs.set('status', params.status)
    if (params.reason) qs.set('reason', params.reason)
    qs.set('limit', String(params.limit ?? 50))
    qs.set('offset', String(params.offset ?? 0))
    return requestJson<{ total: number; limit: number; offset: number; items: MovementRecord[] }>(
      `/movements?${qs.toString()}`,
    )
  },
  runMobilityComparison: (payload: { num_runs: number; base_config?: SimulationConfig }) =>
    requestJson<{ batches: BatchSummary[] }>('/experiments/run-mobility-comparison', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
}
