import numpy as np


def ntc_mean(states):
    return np.asarray(states).mean(axis=0)


def zscore_effect(case, control):
    case = np.asarray(case)
    control = np.asarray(control)
    sd = control.std(axis=0)
    sd[sd == 0] = 1.0
    return (case.mean(axis=0) - control.mean(axis=0)) / sd
