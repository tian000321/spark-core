"""
星火科技确定性核心引擎
星是规则，火是相信。
"""

__version__ = "0.2.0"

from spark_core.compensation import CompensationCalculator, ProductLine, FaultType
from spark_core.degradation import DegradationEngine, DegradationResult, DegradationStep

__all__ = [
    "CompensationCalculator",
    "ProductLine",
    "FaultType",
    "DegradationEngine",
    "DegradationResult",
    "DegradationStep",
]