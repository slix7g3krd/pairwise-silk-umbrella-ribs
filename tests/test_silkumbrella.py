import pytest
import graphics.silkumbrella as mod

CASES = [
    ("sum_sag_surface", (1,)),
    ("sum_transmit_thickness", (1,)),
    ("sum_rib_sweep", (1,)),
    ("sum_frontback_pattern", (1,)),
    ("sum_rib_pool", (1,)),
    ("sum_normal_relight", (1,)),
    ("load_silkumbrella", (1,)),
    ("build_silkumbrella", (1,)),
    ("render_silkumbrella", (1,)),
    ("validate_silkumbrella", (1,)),
    ("metrics_silkumbrella", (1,)),
    ("audit_silkumbrella", (1,)),
    ("fallback_silkumbrella", (1,)),
    ("determinism_silkumbrella", (1,)),
    ("replay_silkumbrella", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
