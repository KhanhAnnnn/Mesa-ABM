import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import { AgentGridSvg } from '../components/AgentGridSvg'
import {
  VI,
  formatInteger,
  formatNumber,
  formatPercent,
  translateAction,
  translateReason,
  translateStrategy,
} from '../localization/vi'
import App from '../App'

describe('Vietnamese Localization & Formatting', () => {
  it('formats numbers and percentages using vi-VN conventions', () => {
    expect(formatNumber(1234.5)).toBe('1.234,50')
    expect(formatInteger(1000)).toBe('1.000')
    expect(formatPercent(75.25)).toBe('75,25%')
    expect(formatPercent(null)).toBe('Chưa có dữ liệu')
  })

  it('translates strategies, actions, and reasons into Vietnamese', () => {
    expect(translateStrategy('always_cooperate')).toBe('Luôn hợp tác')
    expect(translateStrategy('always_defect')).toBe('Luôn ích kỷ')
    expect(translateStrategy('tit_for_tat')).toBe('Có qua có lại')
    expect(translateStrategy('random')).toBe('Ngẫu nhiên')
    expect(translateAction('cooperate')).toBe('Hợp tác')
    expect(translateAction('defect')).toBe('Không hợp tác')
    expect(translateReason('transfer_success')).toContain('thành công')
  })
})

describe('AgentGridSvg', () => {
  it('renders agents on SVG grid and handles click selection', () => {
    const onSelect = vi.fn()
    const onMode = vi.fn()
    render(
      <AgentGridSvg
        width={4}
        height={4}
        agents={[
          {
            agent_id: 1,
            strategy: 'always_cooperate',
            position: [0, 0],
            initial_resources: 80,
            current_resources: 80,
            resource_status: 'surplus',
            cumulative_payoff: 3,
            cooperation_count: 1,
            defection_count: 0,
            interaction_count: 1,
            resources_sent: 5,
            resources_received: 0,
            successful_transactions: 1,
            last_action: 'cooperate',
          },
        ]}
        activePairs={[]}
        selectedAgentId={null}
        onSelectAgent={onSelect}
        vizMode="strategy"
        onChangeVizMode={onMode}
      />,
    )

    expect(screen.getByText('#1')).toBeInTheDocument()
    expect(screen.getByText('80')).toBeInTheDocument()
    fireEvent.click(screen.getByText('#1'))
    expect(onSelect).toHaveBeenCalledWith(1)
  })
})

describe('App Navigation & Theme', () => {
  it('renders Vietnamese sidebar navigation and theme toggle', async () => {
    globalThis.fetch = vi.fn(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({
          simulation_id: 'test',
          status: 'initialized',
          step: 0,
          max_steps: 500,
          speed_ms: 150,
          initial_total_resources: 0,
          resource_conserved: true,
          config: {},
          metrics: {},
          mobility_metrics: {},
          network_metrics: {},
          strategy_metrics: [],
          agents: [],
          latest_interaction: null,
          latest_movement: null,
          active_pairs: [],
          metrics_history: [],
        }),
      } as Response),
    )
    globalThis.WebSocket = vi.fn(() => ({
      onopen: null,
      onmessage: null,
      onclose: null,
      onerror: null,
      close: vi.fn(),
    })) as unknown as typeof WebSocket

    render(<App />)

    await waitFor(() => {
      expect(screen.getByText(VI.app.brand)).toBeInTheDocument()
      expect(screen.getAllByText(VI.nav.overview).length).toBeGreaterThan(0)
      expect(screen.getByText(VI.nav.simulation)).toBeInTheDocument()
      expect(screen.getByText(VI.nav.experiments)).toBeInTheDocument()
    })
  })
})
