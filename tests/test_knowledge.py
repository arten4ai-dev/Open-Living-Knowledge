import sys
from pathlib import Path
import math
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_knowledge import load_units

def test_units():
    units, sources = load_units()
    assert len(units) >= 8
    assert all(m["editorial_status"] in {"draft","reviewed","published"} for m,_ in units.values())
    assert sources

def test_numeric_examples():
    assert sum(range(1,7))/6 == 3.5
    assert (1+4)/2 == 2.5
    assert -math.log(.8) == pytest.approx(.2231, abs=.0001)
    assert -math.log(.2) == pytest.approx(1.6094, abs=.0001)
    assert (2/3)**2*(1-2/3) > .5**2*(1-.5)
