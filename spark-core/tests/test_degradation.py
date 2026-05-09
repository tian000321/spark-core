import pytest
from spark_core.degradation import DegradationEngine


class TestDegradationEngine:
    
    def test_chain_order_is_correct(self):
        chain = DegradationEngine.get_chain()
        assert chain == [
            "retry_current_provider",
            "switch_to_alternative",
            "relax_latency_constraint",
            "relax_price_constraint",
            "request_human_arbitration",
        ]
    
    def test_retry_succeeds_on_first_attempt(self):
        engine = DegradationEngine()
        def task(params):
            return True
        result = engine.execute(task, {"provider": "A"})
        assert result.success is True
        assert result.strategy == "retry_current_provider"
        assert result.human_intervened is False
    
    def test_all_auto_strategies_fail_requests_human(self):
        engine = DegradationEngine()
        def task(params):
            return False
        def human_fn(params):
            return True
        result = engine.execute(task, {"provider": "A"}, human_arbitration_fn=human_fn)
        assert result.human_intervened is True
        assert result.success is True