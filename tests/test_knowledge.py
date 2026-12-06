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
    assert ((1-2)**2+(3-5)**2)/2 == 2.5
    assert (.7*.7*(1-.7)) == pytest.approx(.147)
    assert (-math.log(.8)-math.log(1-.8))/2 == pytest.approx(.9163, abs=.0001)
    assert 7/10 == .7
    assert -math.log(.8) == pytest.approx(.2231, abs=.0001)
    assert -math.log(.2) == pytest.approx(1.6094, abs=.0001)
    assert (2/3)**2*(1-2/3) > .5**2*(1-.5)


def test_probability_examples():
    from itertools import product
    counts = [sum(x) for x in product([0, 1], repeat=2)]
    assert counts.count(1)/len(counts) == .5
    assert .3+.7 == 1

@pytest.mark.parametrize("n,k", [(10,0),(10,7),(10,10),(3,2)])
def test_bernoulli_mle(n,k):
    def likelihood(p):
        return p**k*(1-p)**(n-k)
    optimum = k/n
    assert all(likelihood(optimum) >= likelihood(j/1000)-1e-14 for j in range(1001))

def test_mse_bias_variance_and_gaussian_likelihood():
    vals = [1.,3.,5.]
    truth = 2.
    mean = sum(vals)/len(vals)
    variance = sum((v-mean)**2 for v in vals)/len(vals)
    mse = sum((v-truth)**2 for v in vals)/len(vals)
    assert mse == pytest.approx(variance+(mean-truth)**2)
    y = [1.,3.]
    pred = [2.,5.]
    sigma2 = .7
    sse = sum((a-b)**2 for a,b in zip(y,pred))
    nll = sum(.5*math.log(2*math.pi*sigma2)+(a-b)**2/(2*sigma2) for a,b in zip(y,pred))
    assert nll == pytest.approx(len(y)/2*math.log(2*math.pi*sigma2)+sse/(2*sigma2))

def test_log_loss_likelihood():
    probs = [.8,1-.8]
    assert -math.log(math.prod(probs)) == pytest.approx(sum(-math.log(p) for p in probs))
