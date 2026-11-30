import { useEffect, useRef, useState } from 'react'
import cytoscape, { type Core } from 'cytoscape'
import { Maximize, ZoomIn, ZoomOut } from 'lucide-react'
import {
  RESOURCE_STATUS_COLORS,
  STRATEGY_COLORS,
  VI,
  translateStrategy,
} from '../localization/vi'
import type { NetworkData, StrategyKey } from '../types/simulation'

interface P2PNetworkGraphProps {
  network: NetworkData | null
  vizMode: 'strategy' | 'resource_status'
  selectedAgentId: number | null
  onSelectAgent: (id: number) => void
}

export function P2PNetworkGraph({
  network,
  vizMode,
  selectedAgentId,
  onSelectAgent,
}: P2PNetworkGraphProps) {
  const containerRef = useRef<HTMLDivElement | null>(null)
  const cyRef = useRef<Core | null>(null)
  const [strategyFilter, setStrategyFilter] = useState<'all' | StrategyKey>('all')

  // Initialize Cytoscape instance once
  useEffect(() => {
    if (!containerRef.current) return
    const cy = cytoscape({
      container: containerRef.current,
      style: [
        {
          selector: 'node',
          style: {
            label: 'data(label)',
            'font-size': '9px',
            'font-weight': 'bold',
            color: '#0F172A',
            'text-valign': 'center',
            'text-halign': 'center',
            'background-color': 'data(color)',
            width: 28,
            height: 28,
            'border-width': 1.5,
            'border-color': '#1E293B',
          },
        },
        {
          selector: 'node.selected-node',
          style: {
            'border-width': 3.5,
            'border-color': '#FFFFFF',
            width: 34,
            height: 34,
          },
        },
        {
          selector: 'node.dimmed',
          style: {
            opacity: 0.2,
          },
        },
        {
          selector: 'edge',
          style: {
            width: 1,
            'line-color': '#64748B',
            opacity: 0.4,
            'curve-style': 'haystack',
          },
        },
        {
          selector: 'edge.active-interact',
          style: {
            width: 2.5,
            'line-color': '#F97316',
            opacity: 0.95,
          },
        },
        {
          selector: 'edge.active-success',
          style: {
            width: 3,
            'line-color': '#22C55E',
            opacity: 1,
          },
        },
        {
          selector: 'edge.neighbor-highlight',
          style: {
            width: 2,
            'line-color': '#38BDF8',
            opacity: 0.9,
          },
        },
      ],
      layout: { name: 'preset' },
      minZoom: 0.3,
      maxZoom: 3,
    })

    cy.on('tap', 'node', (evt) => {
      const id = Number(evt.target.id())
      if (!Number.isNaN(id)) {
        onSelectAgent(id)
      }
    })

    cyRef.current = cy
    return () => {
      cy.destroy()
      cyRef.current = null
    }
  }, [onSelectAgent])

  // Sync network data while preserving stable preset positions
  useEffect(() => {
    const cy = cyRef.current
    if (!cy || !network) return

    const existingSim = cy.data('simulationId')
    const needsRebuild =
      existingSim !== network.simulation_id ||
      cy.nodes().length !== network.nodes.length ||
      cy.edges().length !== network.edges.length

    if (needsRebuild) {
      cy.elements().remove()
      cy.data('simulationId', network.simulation_id)

      const elements = [
        ...network.nodes.map((n) => ({
          data: {
            id: String(n.id),
            label: `#${n.id}\n${Math.round(n.resources)}`,
            strategy: n.strategy,
            color:
              vizMode === 'strategy'
                ? STRATEGY_COLORS[n.strategy]
                : RESOURCE_STATUS_COLORS[n.resource_status],
          },
          position: { x: n.position[0] * 64, y: -n.position[1] * 64 },
        })),
        ...network.edges.map((e, idx) => ({
          data: {
            id: `e-${e.source}-${e.target}-${idx}`,
            source: String(e.source),
            target: String(e.target),
          },
        })),
      ]
      cy.add(elements)
      cy.fit(undefined, 24)
    } else {
      // Update node data without changing positions
      for (const n of network.nodes) {
        const node = cy.getElementById(String(n.id))
        if (node.nonempty()) {
          node.data('label', `#${n.id}\n${Math.round(n.resources)}`)
          node.data(
            'color',
            vizMode === 'strategy'
              ? STRATEGY_COLORS[n.strategy]
              : RESOURCE_STATUS_COLORS[n.resource_status],
          )
        }
      }
    }

    // Apply selection, filter, and active edge classes
    cy.nodes().removeClass('selected-node dimmed')
    cy.edges().removeClass('active-interact active-success neighbor-highlight')

    if (strategyFilter !== 'all') {
      cy.nodes().forEach((n) => {
        if (n.data('strategy') !== strategyFilter) n.addClass('dimmed')
      })
    }

    if (selectedAgentId !== null) {
      const sel = cy.getElementById(String(selectedAgentId))
      if (sel.nonempty()) {
        sel.addClass('selected-node')
        sel.connectedEdges().addClass('neighbor-highlight')
      }
    }

    const activeEdgeMap = new Map<string, string>()
    for (const e of network.edges) {
      if (e.active_status) {
        const key = `${Math.min(e.source, e.target)}-${Math.max(e.source, e.target)}`
        activeEdgeMap.set(key, e.active_status)
      }
    }
    cy.edges().forEach((edge) => {
      const s = Number(edge.data('source'))
      const t = Number(edge.data('target'))
      const key = `${Math.min(s, t)}-${Math.max(s, t)}`
      const st = activeEdgeMap.get(key)
      if (st === 'success') edge.addClass('active-success')
      else if (st) edge.addClass('active-interact')
    })
  }, [network, vizMode, selectedAgentId, strategyFilter])

  return (
    <div className="app-surface flex flex-col rounded-xl border p-4 shadow-sm">
      <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
        <h3 className="text-sm font-semibold">Mạng tương tác ngang hàng P2P</h3>
        <div className="flex flex-wrap items-center gap-2">
          <select
            value={strategyFilter}
            onChange={(e) => setStrategyFilter(e.target.value as 'all' | StrategyKey)}
            className="app-muted rounded-lg border px-2.5 py-1 text-xs font-medium"
          >
            <option value="all">{VI.common.all} chiến lược</option>
            <option value="always_cooperate">{translateStrategy('always_cooperate')}</option>
            <option value="always_defect">{translateStrategy('always_defect')}</option>
            <option value="tit_for_tat">{translateStrategy('tit_for_tat')}</option>
            <option value="random">{translateStrategy('random')}</option>
          </select>
          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => cyRef.current?.zoom(cyRef.current.zoom() * 1.2)}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Phóng to"
            >
              <ZoomIn size={14} />
            </button>
            <button
              type="button"
              onClick={() => cyRef.current?.zoom(cyRef.current.zoom() * 0.8)}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Thu nhỏ"
            >
              <ZoomOut size={14} />
            </button>
            <button
              type="button"
              onClick={() => cyRef.current?.fit(undefined, 24)}
              className="app-muted rounded border p-1 hover:opacity-80"
              title="Vừa khung hình"
            >
              <Maximize size={14} />
            </button>
          </div>
        </div>
      </div>

      <div
        ref={containerRef}
        className="app-muted h-[420px] w-full rounded-lg border"
      />

      <div className="text-muted mt-2 flex flex-wrap gap-4 text-xs">
        <span>• Đường xám: Kết nối lân cận</span>
        <span className="text-orange-400">• Đường cam: Cặp vừa tương tác</span>
        <span className="text-emerald-400">• Đường xanh lá: Giao dịch tài nguyên thành công</span>
      </div>
    </div>
  )
}
