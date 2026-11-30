import type {
  ActionKey,
  ResourceStatusKey,
  SimulationStatusKey,
  StrategyKey,
  TransactionStatusKey,
} from '../types/simulation'

export const STRATEGY_COLORS: Record<StrategyKey, string> = {
  always_cooperate: '#22C55E',
  always_defect: '#EF4444',
  tit_for_tat: '#2563EB',
  random: '#EAB308',
}

export const RESOURCE_STATUS_COLORS: Record<ResourceStatusKey, string> = {
  deficient: '#EF4444',
  sufficient: '#EAB308',
  surplus: '#22C55E',
}

export const VI = {
  app: {
    brand: 'MÔ PHỎNG PHI TẬP TRUNG',
    subBrand: 'ABM & Lý thuyết trò chơi',
    fullTitle: 'Mô phỏng chia sẻ tài nguyên phi tập trung',
    version: 'Phiên bản 1.1',
  },
  nav: {
    overview: 'Tổng quan',
    simulation: 'Mô phỏng',
    agents: 'Chi tiết tác tử',
    gameTheory: 'Lý thuyết trò chơi',
    interactions: 'Nhật ký tương tác',
    transactions: 'Nhật ký trao đổi tài nguyên',
    movements: 'Nhật ký di chuyển',
    experiments: 'Phòng thí nghiệm',
    compare: 'So sánh thí nghiệm',
    settings: 'Cài đặt',
    help: 'Hướng dẫn sử dụng',
  },
  header: {
    backendConnected: 'Đã kết nối máy chủ',
    backendDisconnected: 'Mất kết nối máy chủ',
    backendReconnecting: 'Đang kết nối lại...',
    stepLabel: 'Bước mô phỏng',
    lightMode: 'Giao diện sáng',
    darkMode: 'Giao diện tối',
    fullscreen: 'Toàn màn hình',
    exitFullscreen: 'Thoát toàn màn hình',
  },
  buttons: {
    initialize: 'Khởi tạo',
    start: 'Bắt đầu',
    pause: 'Tạm dừng',
    resume: 'Tiếp tục',
    step: 'Chạy một bước',
    stop: 'Dừng mô phỏng',
    reset: 'Đặt lại',
    resetDefaults: 'Khôi phục mặc định',
    apply: 'Áp dụng',
    clearFilters: 'Xóa bộ lọc',
    exportCsv: 'Xuất CSV',
    exportJson: 'Xuất JSON',
    runExperiment: 'Chạy một thí nghiệm',
    runBatch: 'Chạy thí nghiệm hàng loạt',
    runAllPresets: 'Chạy toàn bộ 6 kịch bản mẫu',
    compare: 'So sánh',
    viewDetails: 'Xem chi tiết',
    close: 'Đóng',
  },
  strategies: {
    always_cooperate: 'Luôn hợp tác',
    always_defect: 'Luôn ích kỷ',
    tit_for_tat: 'Có qua có lại',
    random: 'Ngẫu nhiên',
  } as Record<StrategyKey, string>,
  actions: {
    cooperate: 'Hợp tác',
    defect: 'Không hợp tác',
  } as Record<ActionKey, string>,
  statuses: {
    idle: 'Chưa hoạt động',
    initialized: 'Đã khởi tạo',
    running: 'Đang mô phỏng',
    paused: 'Đã tạm dừng',
    stopped: 'Đã dừng',
    completed: 'Đã hoàn thành',
    error: 'Có lỗi xảy ra',
  } as Record<SimulationStatusKey, string>,
  resourceStatuses: {
    deficient: 'Thiếu tài nguyên',
    sufficient: 'Vừa đủ tài nguyên',
    surplus: 'Dư thừa tài nguyên',
  } as Record<ResourceStatusKey, string>,
  txStatuses: {
    success: 'Thành công',
    skipped: 'Đã bỏ qua',
    failed: 'Thất bại',
  } as Record<TransactionStatusKey, string>,
  reasons: {
    always_cooperate: 'Tác tử sử dụng chiến lược Luôn hợp tác.',
    always_defect: 'Tác tử sử dụng chiến lược Luôn ích kỷ.',
    first_interaction: 'Đây là lần tương tác đầu tiên với đối phương nên tác tử lựa chọn hợp tác.',
    opponent_last_cooperate: 'Đối phương đã hợp tác trong lần tương tác trước.',
    opponent_last_defect: 'Đối phương đã không hợp tác trong lần tương tác trước.',
    random_cooperate: 'Tác tử lựa chọn hợp tác theo xác suất ngẫu nhiên.',
    random_defect: 'Tác tử lựa chọn không hợp tác theo xác suất ngẫu nhiên.',
    insufficient_resources: 'Tác tử không có đủ tài nguyên dư thừa để chia sẻ.',
    receiver_not_deficient: 'Đối phương không bị thiếu tài nguyên.',
    transfer_success: 'Trao đổi tài nguyên thành công.',
    no_valid_neighbor: 'Không tìm thấy tác tử lân cận phù hợp.',
    donor_defected: 'Tác tử từ chối chia sẻ tài nguyên.',
    mutual_defection: 'Cả hai tác tử đều từ chối chia sẻ tài nguyên.',
    both_surplus_or_sufficient: 'Không có tác tử nào bị thiếu tài nguyên.',
  } as Record<string, string>,
  scenarios: {
    full_cooperation: 'Hợp tác hoàn toàn',
    full_defection: 'Ích kỷ hoàn toàn',
    cooperation_vs_defection: 'Hợp tác và ích kỷ',
    memory_based_cooperation: 'Hợp tác dựa trên lịch sử tương tác',
    mixed_strategies: 'Chiến lược hỗn hợp',
    tit_for_tat_dominant: 'Ưu thế chiến lược có qua có lại',
    custom_scenario: 'Kịch bản tùy chỉnh',
    mobility_a_static: 'A – Tác tử tĩnh',
    mobility_b_random_walk: 'B – Khám phá ngẫu nhiên',
    mobility_c_astar_local: 'C – A* cục bộ (Event-Driven)',
    mobility_d_astar_wide: 'D – A* quan sát mở rộng (R=5)',
    mobility_e_astar_memory: 'E – A* có bộ nhớ tìm kiếm',
    mobility_f_astar_every_step: 'F – A* lập lại mỗi bước',
  } as Record<string, string>,
  movementStatuses: {
    disabled: 'Đã tắt di chuyển',
    stationary: 'Đứng yên',
    observing: 'Đang quan sát',
    searching: 'Đang tìm kiếm',
    path_planned: 'Đã lập đường đi A*',
    moving_to_target: 'Đang di chuyển tới mục tiêu',
    exploring: 'Đang khám phá ngẫu nhiên',
    in_interaction_range: 'Đã vào vùng tương tác',
    waiting_for_interaction: 'Đang chờ tương tác',
    path_blocked: 'Đường đi bị chặn',
    no_valid_target: 'Không tìm thấy mục tiêu',
    no_valid_path: 'Không tìm thấy đường đi',
    resource_sufficient: 'Đứng yên (đã đủ tài nguyên)',
  } as Record<string, string>,
  movementReasons: {
    astar_step: 'Di chuyển theo đường đi tối ưu A*',
    exploration_fallback: 'Khám phá ngẫu nhiên do chưa có mục tiêu hoặc đường đi',
    random_walk_mode: 'Di chuyển ngẫu nhiên (chế độ Random Walk)',
  } as Record<string, string>,
  replanningTriggers: {
    no_target: 'Chưa có mục tiêu',
    target_avoided: 'Mục tiêu đang bị tạm tránh',
    target_out_of_observation: 'Mục tiêu ra khỏi vùng quan sát',
    target_no_surplus: 'Mục tiêu không còn dư tài nguyên',
    every_step_mode: 'Lập lại kế hoạch mỗi bước',
    empty_remaining_path: 'Đường đi còn lại rỗng',
    next_cell_blocked: 'Ô tiếp theo bị chiếm dụng',
    goal_invalidated: 'Ô đích tương tác không còn hợp lệ',
    goal_occupied: 'Ô đích tương tác đã bị chiếm dụng',
  } as Record<string, string>,
  metrics: {
    totalAgents: 'Tổng số tác tử',
    simulationStep: 'Bước mô phỏng',
    totalResources: 'Tổng tài nguyên',
    cooperationRate: 'Tỷ lệ hợp tác',
    defectionRate: 'Tỷ lệ không hợp tác',
    sufficiencyRate: 'Tỷ lệ tác tử đủ tài nguyên',
    giniCoefficient: 'Hệ số Gini',
    avgPayoff: 'Điểm lợi ích trung bình',
    avgPayoffPerInteraction: 'Điểm lợi ích TB / lượt tương tác',
    interactionCount: 'Số lượt tương tác',
    transactionCount: 'Số lượt trao đổi tài nguyên',
    transferredResources: 'Tổng tài nguyên đã trao đổi',
    resourceStd: 'Độ lệch chuẩn tài nguyên',
    conserved: 'Bảo toàn tài nguyên: Đạt',
    notConserved: 'Cảnh báo: Sai lệch tổng tài nguyên',
  },
  config: {
    title: 'Bảng cấu hình mô phỏng',
    numAgents: 'Số lượng tác tử',
    gridWidth: 'Chiều rộng lưới',
    gridHeight: 'Chiều cao lưới',
    minResources: 'Tài nguyên ban đầu tối thiểu',
    maxResources: 'Tài nguyên ban đầu tối đa',
    threshold: 'Ngưỡng tài nguyên cần thiết',
    maxTransfer: 'Lượng tài nguyên chia sẻ tối đa',
    steps: 'Số bước mô phỏng',
    radius: 'Bán kính tương tác',
    neighborhoodType: 'Kiểu vùng lân cận',
    moore: 'Vùng lân cận Moore (8 hướng)',
    vonNeumann: 'Vùng lân cận Von Neumann (4 hướng)',
    seed: 'Hạt giống ngẫu nhiên',
    cooperatorRatio: 'Tỷ lệ Luôn hợp tác (%)',
    defectorRatio: 'Tỷ lệ Luôn ích kỷ (%)',
    tftRatio: 'Tỷ lệ Có qua có lại (%)',
    randomRatio: 'Tỷ lệ Ngẫu nhiên (%)',
    randomProb: 'Xác suất hợp tác ngẫu nhiên',
    payoffMatrix: 'Ma trận lợi ích',
    speed: 'Tốc độ chạy mô phỏng',
    editingLabel: 'Cấu hình đang chỉnh sửa',
    activeLabel: 'Cấu hình phiên đang chạy',
    pendingWarning: 'Cấu hình đang chỉnh sửa khác với phiên đang chạy. Nhấn "Khởi tạo" để áp dụng.',
    lockedNotice: 'Các tham số cấu trúc được khóa trong khi mô phỏng đang chạy.',
  },
  common: {
    noData: 'Chưa có dữ liệu',
    loading: 'Đang tải dữ liệu...',
    na: 'Chưa có dữ liệu',
    unitResource: 'đơn vị',
    unitStep: 'bước',
    all: 'Tất cả',
  },
}

const numFmt2 = new Intl.NumberFormat('vi-VN', {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
})

const numFmt4 = new Intl.NumberFormat('vi-VN', {
  minimumFractionDigits: 4,
  maximumFractionDigits: 4,
})

const intFmt = new Intl.NumberFormat('vi-VN', {
  maximumFractionDigits: 0,
})

export function formatNumber(value: number | null | undefined, decimals = 2): string {
  if (value === null || value === undefined || Number.isNaN(value)) {
    return VI.common.na
  }
  if (decimals === 0) return intFmt.format(Math.round(value))
  if (decimals === 4) return numFmt4.format(value)
  return numFmt2.format(value)
}

export function formatInteger(value: number | null | undefined): string {
  if (value === null || value === undefined || Number.isNaN(value)) {
    return VI.common.na
  }
  return intFmt.format(Math.round(value))
}

export function formatPercent(value: number | null | undefined): string {
  if (value === null || value === undefined || Number.isNaN(value)) {
    return VI.common.na
  }
  return `${numFmt2.format(value)}%`
}

export function translateStrategy(key: StrategyKey | string): string {
  return VI.strategies[key as StrategyKey] ?? 'Chiến lược khác'
}

export function translateAction(key: ActionKey | string | null | undefined): string {
  if (!key) return VI.common.na
  return VI.actions[key as ActionKey] ?? 'Chưa xác định'
}

export function translateStatus(key: SimulationStatusKey | string): string {
  return VI.statuses[key as SimulationStatusKey] ?? 'Chưa xác định'
}

export function translateResourceStatus(key: ResourceStatusKey | string): string {
  return VI.resourceStatuses[key as ResourceStatusKey] ?? 'Chưa xác định'
}

export function translateTxStatus(key: TransactionStatusKey | string): string {
  return VI.txStatuses[key as TransactionStatusKey] ?? 'Chưa xác định'
}

export function translateReason(key: string): string {
  return VI.reasons[key] ?? 'Quyết định dựa trên trạng thái cục bộ.'
}

export function translateScenario(key: string): string {
  return VI.scenarios[key] ?? key
}

export function translateMovementStatus(key: string | null | undefined): string {
  if (!key) return VI.common.na
  return VI.movementStatuses[key] ?? 'Chưa xác định'
}

export function translateMovementReason(key: string | null | undefined): string {
  if (!key) return VI.common.na
  return VI.movementReasons[key] ?? 'Di chuyển cục bộ'
}

export function translateReplanTrigger(key: string | null | undefined): string {
  if (!key) return VI.common.na
  return VI.replanningTriggers[key] ?? 'Cập nhật kế hoạch'
}
