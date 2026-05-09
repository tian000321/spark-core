"""
星火科技确定性降级链引擎
自愈型可靠性协议 (SHRP) 核心实现
星是规则，火是相信。
"""

from enum import Enum
from dataclasses import dataclass
from typing import Optional, Callable, Any


class DegradationStep(Enum):
    RETRY_CURRENT = ("retry_current_provider", 3)
    SWITCH_PROVIDER = ("switch_to_alternative", 1)
    RELAX_LATENCY = ("relax_latency_constraint", 1)
    RELAX_PRICE = ("relax_price_constraint", 1)
    REQUEST_HUMAN = ("request_human_arbitration", 1)

    def __init__(self, step_name: str, max_attempts: int):
        self.step_name = step_name
        self.max_attempts = max_attempts


@dataclass
class DegradationResult:
    success: bool
    strategy: str
    attempts: int
    human_intervened: bool
    log: list[str]


class DegradationEngine:
    """
    自愈降级链引擎
    硬编码规则：
    - 四级降级链顺序固定
    - 仅当所有降级策略耗尽后才请求人类介入
    """

    CHAIN = [
        DegradationStep.RETRY_CURRENT,
        DegradationStep.SWITCH_PROVIDER,
        DegradationStep.RELAX_LATENCY,
        DegradationStep.RELAX_PRICE,
        DegradationStep.REQUEST_HUMAN,
    ]

    @classmethod
    def get_chain(cls) -> list[str]:
        return [step.step_name for step in cls.CHAIN]

    def execute(
        self,
        task_func: Callable[[dict[str, Any]], bool],
        initial_params: dict[str, Any],
        relax_latency_fn: Optional[Callable] = None,
        relax_price_fn: Optional[Callable] = None,
        human_arbitration_fn: Optional[Callable] = None,
    ) -> DegradationResult:
        log: list[str] = []
        params = initial_params.copy()
        attempts = 0

        for step in self.CHAIN:
            for attempt in range(1, step.max_attempts + 1):
                attempts += 1
                log.append(f"[Step={step.step_name}] Attempt={attempt}/{step.max_attempts}")

                if step == DegradationStep.RETRY_CURRENT:
                    if task_func(params):
                        return DegradationResult(True, step.step_name, attempts, False, log)

                elif step == DegradationStep.SWITCH_PROVIDER:
                    params["provider_index"] = params.get("provider_index", 0) + 1
                    if task_func(params):
                        return DegradationResult(True, step.step_name, attempts, False, log)

                elif step == DegradationStep.RELAX_LATENCY:
                    if relax_latency_fn:
                        params = relax_latency_fn(params)
                    if task_func(params):
                        return DegradationResult(True, step.step_name, attempts, False, log)

                elif step == DegradationStep.RELAX_PRICE:
                    if relax_price_fn:
                        params = relax_price_fn(params)
                    if task_func(params):
                        return DegradationResult(True, step.step_name, attempts, False, log)

                elif step == DegradationStep.REQUEST_HUMAN:
                    log.append("[HUMAN_ARBITRATION] 所有降级策略耗尽，请求人类介入")
                    if human_arbitration_fn and human_arbitration_fn(params):
                        return DegradationResult(True, step.step_name, attempts, True, log)
                    return DegradationResult(False, step.step_name, attempts, True, log)

        return DegradationResult(False, "exhausted", attempts, False, log)