import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { BrowserRouter, Route, Routes } from 'react-router-dom'
import { MainLayout } from './layouts/MainLayout'
import { AgentInspectorPage } from './pages/AgentInspectorPage'
import { ExperimentComparePage } from './pages/ExperimentComparePage'
import { ExperimentLabPage } from './pages/ExperimentLabPage'
import { GameTheoryPage } from './pages/GameTheoryPage'
import { HelpPage } from './pages/HelpPage'
import { InteractionJournalPage } from './pages/InteractionJournalPage'
import { MovementJournalPage } from './pages/MovementJournalPage'
import { OverviewPage } from './pages/OverviewPage'
import { SettingsPage } from './pages/SettingsPage'
import { SimulationPage } from './pages/SimulationPage'
import { TransactionJournalPage } from './pages/TransactionJournalPage'
import { SimulationProvider } from './stores/simulationStore'

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: false,
      retry: 1,
    },
  },
})

export function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <SimulationProvider>
        <BrowserRouter>
          <Routes>
            <Route element={<MainLayout />}>
              <Route path="/" element={<OverviewPage />} />
              <Route path="/simulation" element={<SimulationPage />} />
              <Route path="/agents" element={<AgentInspectorPage />} />
              <Route path="/game-theory" element={<GameTheoryPage />} />
              <Route path="/interactions" element={<InteractionJournalPage />} />
              <Route path="/transactions" element={<TransactionJournalPage />} />
              <Route path="/movements" element={<MovementJournalPage />} />
              <Route path="/experiments" element={<ExperimentLabPage />} />
              <Route path="/experiments/compare" element={<ExperimentComparePage />} />
              <Route path="/settings" element={<SettingsPage />} />
              <Route path="/help" element={<HelpPage />} />
            </Route>
          </Routes>
        </BrowserRouter>
      </SimulationProvider>
    </QueryClientProvider>
  )
}

export default App
