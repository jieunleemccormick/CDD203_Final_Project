import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.dspin_program import clamp_states, program_energy


def test_program_energy_shape():
    states = np.array([[1, 0], [-1, 1]])
    j = np.eye(2)
    out = program_energy(states, j)
    assert out.shape == (2,)


def test_clamp_states():
    states = np.zeros((2, 3), dtype=int)
    clamped = clamp_states(states, {1: 1})
    assert clamped[:, 1].tolist() == [1, 1]
