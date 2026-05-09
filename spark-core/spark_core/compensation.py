"""
星火科技确定性赔付引擎
信任可计量协议 (TaaSP) 核心实现
星是规则，火是相信。赔率不低于服务费 200%。
"""

from enum import Enum


class ProductLine(Enum):
    AURA = "aura"
    SPARK_ONE = "spark_one"


class FaultType(Enum):
    FOUNDER_ERROR = "founder_error"
    SUPPLIER_OUTAGE = "supplier_outage"
    SUPPLIER_DATA_LOSS = "supplier_data_loss"
    AMBIANCE_OUTAGE = "ambiance_outage"
    GPU_DEPLOY_FAILED = "gpu_deploy_failed"


class CompensationCalculator:
    """
    赔付计算引擎
    硬编码规则：
    - 赔付赔率: 不低于服务费 200% (COMPENSATION_RATE = 2.0)
    - 单次赔付上限: ¥200
    - Aura: 按秒累计赔付
    - Spark One: 按次赔付
    """
    
    COMPENSATION_RATE = 2.0
    MAX_COMPENSATION = 200.0
    
    @classmethod
    def calculate(
        cls,
        product_line: ProductLine,
        fault_type: FaultType,
        cost: float,
        duration_seconds: int = 0
    ) -> float:
        if fault_type in (
            FaultType.FOUNDER_ERROR,
            FaultType.SUPPLIER_DATA_LOSS,
            FaultType.AMBIANCE_OUTAGE,
        ):
            raw = cost * cls.COMPENSATION_RATE
        elif fault_type == FaultType.SUPPLIER_OUTAGE:
            if product_line == ProductLine.AURA:
                raw = cost + (cost / 3600 * duration_seconds) * cls.COMPENSATION_RATE
            else:
                raw = cost
        elif fault_type == FaultType.GPU_DEPLOY_FAILED:
            raw = cost * cls.COMPENSATION_RATE
        else:
            return 0.0
        return min(raw, cls.MAX_COMPENSATION)