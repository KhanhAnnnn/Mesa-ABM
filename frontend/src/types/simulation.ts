export type StrategyKey =
  | 'always_cooperate'
  | 'always_defect'
  | 'tit_for_tat'
  | 'random';

export type ActionKey = 'cooperate' | 'defect';

export type ResourceStatusKey = 'deficient' | 'sufficient' | 'surplus';

export type SimulationStatusKey =
  | 'idle'
  | 'initialized'
  | 'running'
  | 'paused'
  | 'stopped'
  | 'completed'
  | 'error';

export type TransactionStatusKey = 'success' | 'skipped' | 'failed';

export type MovementStatusKey =
  | 'disabled'
  | 'stationary'
  | 'observing'
  | 'searching'
  | 'path_planned'
  | 'moving_to_target'
  | 'exploring'
  | 'in_interaction_range'
  | 'waiting_for_interaction'
  | 'path_blocked'
  | 'no_valid_target'
  | 'no_valid_path'
  | 'resource_sufficient';

export interface MobilityConfig {
  mobility_enabled: boolean;
  movement_algorithm: 'a_star' | 'random_walk';
  movement_eligibility: 'deficient_only';
  observation_radius: number;
  movement_speed: number;
  movement_neighborhood: string;
  orthogonal_movement_cost: number;
  diagonal_movement_cost: number;
  replanning_mode: 'event_driven' | 'every_step';
  exploration_enabled: boolean;
  exploration_algorithm: string;
  resource_search_memory: boolean;
  failed_request_limit: number;
  target_cooldown_steps: number;
  resource_movement_cost: number;
  record_astar_trace?: boolean;
}

export interface PayoffMatrix {
  T: number;
  R: number;
  P: number;
  S: number;
}

export interface SimulationConfig {
  num_agents: number;
  grid_width: number;
  grid_height: number;
  min_initial_resources: number;
  max_initial_resources: number;
  resource_threshold: number;
  max_transfer_amount: number;
  simulation_steps: number;
  neighborhood_type: string;
  neighborhood_radius: number;
  agent_movement: boolean;
  random_seed: number;
  network_topology: string;
  cooperator_ratio: number;
  defector_ratio: number;
  tit_for_tat_ratio: number;
  random_ratio: number;
  random_cooperation_prob: number;
  payoff_matrix: PayoffMatrix;
  mobility?: MobilityConfig;
}

export interface AgentSummary {
  agent_id: number;
  strategy: StrategyKey;
  position: [number, number];
  initial_resources: number;
  current_resources: number;
  resource_status: ResourceStatusKey;
  cumulative_payoff: number;
  cooperation_count: number;
  defection_count: number;
  interaction_count: number;
  resources_sent: number;
  resources_received: number;
  successful_transactions: number;
  last_action: ActionKey | null;
  movement_status?: MovementStatusKey;
  target_agent_id?: number | null;
  target_position?: [number, number] | null;
  remaining_path?: Array<[number, number]>;
  movement_count?: number;
  total_distance_traveled?: number;
}

export interface AgentNeighbor {
  agent_id: number;
  strategy: StrategyKey;
  resources: number;
  resource_status: ResourceStatusKey;
  position: [number, number] | null;
}

export interface AgentDetail {
  agent_id: number;
  strategy: StrategyKey;
  position: [number, number] | null;
  initial_resources: number;
  current_resources: number;
  resource_threshold: number;
  resource_status: ResourceStatusKey;
  cumulative_payoff: number;
  cooperation_count: number;
  defection_count: number;
  interaction_count: number;
  resources_sent: number;
  resources_received: number;
  successful_transactions: number;
  last_action: ActionKey | null;
  last_interaction_step: number | null;
  neighbors: AgentNeighbor[];
  opponent_memory: Record<string, ActionKey>;
  interaction_history: Array<{
    step: number;
    opponent_id: number;
    own_action: ActionKey;
    opponent_action: ActionKey;
    payoff: number;
    reason: string;
    resources_after: number;
  }>;
  transaction_history: TransactionRecord[];
}

export interface SystemMetrics {
  step: number;
  total_agents: number;
  total_resources: number;
  average_resources: number;
  resource_std: number;
  min_resources: number;
  max_resources: number;
  gini_coefficient: number;
  resource_sufficiency_rate: number | null;
  resource_deficiency_rate: number | null;
  step_cooperation_rate: number | null;
  step_defection_rate: number | null;
  cooperation_rate: number | null;
  defection_rate: number | null;
  total_payoff: number;
  average_payoff: number;
  step_interaction_count: number;
  interaction_count: number;
  step_successful_transaction_count: number;
  successful_transaction_count: number;
  step_transferred_resources: number;
  total_transferred_resources: number;
  total_movements?: number;
  step_movements?: number;
  searching_agents_count?: number;
  average_distance_traveled?: number;
  pathfinding_count?: number;
  replanning_count?: number;
  pathfinding_success_rate?: number | null;
  target_reach_rate?: number | null;
  search_success_rate?: number | null;
  average_search_duration?: number | null;
  edge_count?: number;
  network_density?: number;
  isolated_agent_count?: number;
}

export interface StrategyMetrics {
  strategy: StrategyKey;
  agent_count: number;
  average_resources: number | null;
  average_cumulative_payoff: number | null;
  average_payoff_per_interaction: number | null;
  cooperation_rate: number | null;
  average_resources_sent: number | null;
  average_resources_received: number | null;
  resource_sufficiency_rate: number | null;
  total_transactions: number;
}

export interface InteractionRecord {
  interaction_id: number;
  step: number;
  agent_a_id: number;
  agent_b_id: number;
  strategy_a: StrategyKey;
  strategy_b: StrategyKey;
  action_a: ActionKey;
  action_b: ActionKey;
  payoff_a: number;
  payoff_b: number;
  reason_a: string;
  reason_b: string;
  transferred_resources: number;
  transaction_status: TransactionStatusKey;
}

export interface TransactionRecord {
  transaction_id: number;
  step: number;
  donor_id: number;
  receiver_id: number;
  donor_strategy: StrategyKey;
  receiver_strategy: StrategyKey;
  donor_resources_before: number;
  receiver_resources_before: number;
  transfer_amount: number;
  donor_resources_after: number;
  receiver_resources_after: number;
  status: TransactionStatusKey;
  reason: string;
}

export interface ActivePair {
  agent_a_id: number;
  agent_b_id: number;
  transaction_status: TransactionStatusKey;
  transferred_resources: number;
}

export interface SimulationSnapshot {
  simulation_id: string;
  status: SimulationStatusKey;
  step: number;
  max_steps: number;
  speed_ms: number;
  initial_total_resources: number;
  resource_conserved: boolean;
  config: SimulationConfig;
  metrics: SystemMetrics;
  mobility_metrics?: MobilityMetrics;
  network_metrics?: NetworkMetrics;
  strategy_metrics: StrategyMetrics[];
  agents: AgentSummary[];
  latest_interaction: InteractionRecord | null;
  latest_movement?: MovementRecord | null;
  active_pairs: ActivePair[];
  metrics_history: SystemMetrics[];
}

export interface MobilityMetrics {
  mobility_enabled: boolean;
  total_movements: number;
  step_movements: number;
  moving_agents_count: number;
  searching_agents_count: number;
  stationary_agents_count: number;
  average_distance_traveled: number;
  total_distance_traveled: number;
  exploration_movement_count: number;
  target_oriented_movement_count: number;
  blocked_movement_count: number;
  pathfinding_count: number;
  replanning_count: number;
  successful_pathfinding_count: number;
  failed_pathfinding_count: number;
  pathfinding_success_rate: number | null;
  average_path_length: number;
  average_expanded_nodes: number;
  average_pathfinding_execution_time: number;
  target_reached_count: number;
  target_reach_rate: number | null;
  resource_acquisition_success_count: number;
  search_success_rate: number | null;
  average_search_duration: number | null;
}

export interface NetworkMetrics {
  edge_count: number;
  new_edge_count: number;
  removed_edge_count: number;
  average_degree: number;
  network_density: number;
  connected_components_count: number;
  isolated_agent_count: number;
  isolated_agent_rate: number;
  average_unique_neighbors: number;
}

export interface MovementRecord {
  movement_id: number;
  simulation_id: string;
  step: number;
  agent_id: number;
  strategy: StrategyKey;
  resources_before: number;
  previous_position: [number, number];
  new_position: [number, number];
  movement_algorithm: string;
  movement_type: string;
  target_agent_id: number | null;
  target_resources: number | null;
  path_length_before: number;
  path_length_after: number;
  movement_status: MovementStatusKey;
  movement_reason: string;
  replanning_trigger: string | null;
  pathfinding_execution_time: number;
  expanded_nodes_count: number;
}

export interface AgentMobilityDetail {
  agent_id: number;
  movement_status: MovementStatusKey;
  current_position: [number, number] | null;
  initial_position: [number, number] | null;
  movement_count: number;
  total_distance_traveled: number;
  target_agent_id: number | null;
  target_position: [number, number] | null;
  target_resources_at_plan: number | null;
  observation_radius: number;
  observed_agents_count: number;
  planned_path_length: number;
  remaining_path_length: number;
  path_cost: number;
  pathfinding_count: number;
  replan_count: number;
  expanded_nodes_count: number;
  last_pathfinding_duration: number;
  last_replan_reason: string | null;
  encountered_agents_count: number;
}

export interface AgentObservation {
  agent_id: number;
  observer_position?: [number, number];
  observation_radius: number;
  observed_cells: Array<[number, number]>;
  occupied_cells: Array<[number, number]>;
  empty_cells: Array<[number, number]>;
  observed_agents: Array<{
    agent_id: number;
    position: [number, number];
    resources: number;
    resource_threshold: number;
    surplus: number;
  }>;
  observation_step: number;
}

export interface AgentPathDetail {
  agent_id: number;
  target_agent_id: number | null;
  target_position: [number, number] | null;
  planned_path: Array<[number, number]>;
  remaining_path: Array<[number, number]>;
  path_cost: number;
  path_length: number;
  astar: {
    success: boolean;
    start_position: [number, number];
    goal_position: [number, number] | null;
    valid_goals: Array<[number, number]>;
    expanded_nodes: Array<[number, number]>;
    expanded_nodes_count: number;
    execution_time: number;
    failure_reason: string | null;
    heuristic: string;
    node_traces: Array<{
      position: [number, number];
      g: number;
      h: number;
      f: number;
      parent: [number, number] | null;
    }>;
  } | null;
  occupied_cells: Array<[number, number]>;
  observed_cells: Array<[number, number]>;
}

export interface NetworkData {
  simulation_id: string;
  step: number;
  nodes: Array<{
    id: number;
    strategy: StrategyKey;
    resources: number;
    resource_status: ResourceStatusKey;
    position: [number, number];
    cumulative_payoff: number;
  }>;
  edges: Array<{
    source: number;
    target: number;
    active_status: TransactionStatusKey | null;
  }>;
}

export interface StatSummary {
  mean: number | null;
  std: number | null;
  min: number | null;
  max: number | null;
}

export interface BatchSummary {
  batch_id: string;
  scenario_key: string;
  experiment_name: string;
  num_runs: number;
  duration_seconds: number;
  cooperation_rate: StatSummary;
  gini_coefficient: StatSummary;
  resource_sufficiency_rate: StatSummary;
  average_payoff: StatSummary;
  total_transferred_resources: StatSummary;
  successful_transaction_count: StatSummary;
  strategy_payoff_per_interaction: Record<StrategyKey, StatSummary>;
}

export interface ExperimentRun {
  experiment_id: string;
  experiment_name: string;
  scenario_key: string;
  random_seed: number;
  steps_executed: number;
  execution_status: SimulationStatusKey;
  duration_seconds: number;
  final_metrics: SystemMetrics;
  strategy_metrics: StrategyMetrics[];
  config: SimulationConfig;
}
