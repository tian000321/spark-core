import pytest
from spark_core.compensation import CompensationCalculator, ProductLine, FaultType


class TestCompensationCalculator:
    
    def test_aura_ambiance_outage_double(self):
        amount = CompensationCalculator.calculate(
            ProductLine.AURA, FaultType.AMBIANCE_OUTAGE, 30.0
        )
        assert amount == 60.0
    
    def test_aura_founder_error_with_cap(self):
        amount = CompensationCalculator.calculate(
            ProductLine.AURA, FaultType.FOUNDER_ERROR, 150.0
        )
        assert amount == 200.0
    
    def test_spark_one_gpu_deploy_failed(self):
        amount = CompensationCalculator.calculate(
            ProductLine.SPARK_ONE, FaultType.GPU_DEPLOY_FAILED, 50.0
        )
        assert amount == 100.0
    
    def test_spark_one_supplier_outage_no_per_second(self):
        amount = CompensationCalculator.calculate(
            ProductLine.SPARK_ONE, FaultType.SUPPLIER_OUTAGE, 50.0, 3600
        )
        assert amount == 50.0
    
    def test_zero_cost(self):
        amount = CompensationCalculator.calculate(
            ProductLine.SPARK_ONE, FaultType.GPU_DEPLOY_FAILED, 0.0
        )
        assert amount == 0.0