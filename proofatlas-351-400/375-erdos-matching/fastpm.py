"""ctypes wrapper for fastpm.c; drop-in replacement for emc_lazy.find_pms (same arguments,
same exhaustive guarantee: [] only if there is no partition)."""
import ctypes, os
import numpy as np
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "libfastpm.so"))
_lib.find.restype = ctypes.c_int
_lib.find.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, ctypes.c_void_p]
def _find(arr, m, R, t, cap):
    out = np.zeros(max(1, cap) * t, dtype=np.uint64)
    c = _lib.find(arr.ctypes.data, len(arr), m, R, t, cap, out.ctypes.data)
    return [[int(x) for x in out[i*t:(i+1)*t]] for i in range(c)]
def find_pms(chosen_masks, m, k, t, cap, rng=None):
    ch = list(chosen_masks)
    if rng is not None: rng.shuffle(ch)
    arr = np.array(ch, dtype=np.uint64)
    full = (1 << m) - 1
    if rng is None:
        return _find(arr, m, full, t, cap)
    tops = [M for M in ch if M & 1]
    per = max(1, cap // max(1, len(tops)) * 2)
    out = []
    for M in tops:
        lim = min(cap, len(out) + per) - len(out)
        if lim <= 0: break
        out += [[M] + p for p in _find(arr, m, full & ~M, t - 1, lim)]
        if len(out) >= cap: break
    if not out:
        out = _find(arr, m, full, t, cap)
    return out

_lib.lower.restype = ctypes.c_int
_lib.lower.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]
def lower(P, m, k):
    """Strengthened version of the partition P (list of masks); see fastpm.c."""
    a = np.array(P, dtype=np.uint64)
    _lib.lower(a.ctypes.data, len(a), m, k)
    Q = [int(x) for x in a]
    u = 0
    for M in Q:
        assert bin(M).count("1") == k and u & M == 0
        u |= M
    assert u == (1 << m) - 1
    return Q
