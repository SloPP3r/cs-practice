import numpy as np

def make_hours():
    res = np.arrange(0,22,3)
    return res.tolist()

def vector_report(values):
    arr = np.asarray(values, dtype=float)
    res = {}
    res["third"] = arr[2].tolist()
    res["last"] = arr[-1].tolist()
    res["middle"] = arr[2:5].tolist()
    res["every_second"] = arr[1::2].tolist()
    res["reversed"] = arr[::-1].tolist()
    return res

def change_vector(values):
    res = np.asarray(values)
    res[2:5] = 99
    res[1::2] = -1
    return res.tolist()

def cap_above(values, limit):
    arr = np.array(values)
    arr[arr > limit] = limit
    return arr.tolist()

def celsius_to_fahrenheit(values):
    arr = np.array(values)
    res = arr * 9 / 5 + 32
    return res.tolist()

