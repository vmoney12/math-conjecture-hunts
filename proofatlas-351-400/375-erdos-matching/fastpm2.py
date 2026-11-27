"""ctypes wrapper for fastpm2.c (partition search with dominance pruning for shifted families).
Drop-in replacement for fastpm.find_pms: same arguments, same exhaustive guarantee ([] only if
there is no partition).  The family passed in must be shifted (a componentwise down-set)."""
import ctypes, os
import numpy as np
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), "libfastpm2.so"))
_lib.find.restype = ctypes.c_int
_lib.find.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_uint64, ctypes.c_int, ctypes.c_int, ctypes.c_void_p]
_lib.find_tops.restype = ctypes.c_int
_lib.find_tops.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_void_p]
def _rows(out, c, t): return [[int(x) for x in out[i*t:(i+1)*t]] for i in range(c)]
def find_all(chosen_masks, m, t, cap, R=None):
    arr = np.array(list(chosen_masks), dtype=np.uint64)
    R = (1 << m) - 1 if R is None else R
    out = np.zeros(max(1, cap) * t, dtype=np.uint64)
    return _rows(out, _lib.find(arr.ctypes.data, len(arr), m, R, t, cap, out.ctypes.data), t)
def find_pms(chosen_masks, m, k, t, cap, rng=None):
    ch = list(chosen_masks)
    if rng is None:
        return find_all(ch, m, t, cap)
    arr = np.array(ch, dtype=np.uint64)
    tops = [M for M in ch if M & 1]
    rng.shuffle(tops)
    per = max(1, cap // max(1, len(tops)) * 2)
    ta = np.array(tops if tops else [0], dtype=np.uint64)
    out = np.zeros(max(1, cap) * t, dtype=np.uint64)
    c = _lib.find_tops(arr.ctypes.data, len(arr), ta.ctypes.data, len(tops), m, t, cap, per, out.ctypes.data)
    return _rows(out, c, t)
from fastpm import lower
