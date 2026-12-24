import pytest
import random

PLATFORM = 5


@pytest.mark.flaky(reruns=8, reruns_delay=2)
def test_reruns():

    assert random.choice([0, 0, 0, 1, 2, False, None])


@pytest.mark.flaky(reruns=3, reruns_delay=2)
class TestReruns:
    def test_rerun_1(self):
        assert random.choice([True, False])

    def test_rerun_2(self):
        assert random.choice([True, False])


@pytest.mark.flaky(reruns=3, reruns_delay=3, condition=PLATFORM > 3)
def test_rerun_with_conditional():
    assert random.choice([True, False])
