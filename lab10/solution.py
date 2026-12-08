import numpy as np

def make_table(rows, columns):
    res = np.arange(rows * columns).reshape(rows, columns)
    return res.tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    mt = np.array(matrix)
    result = mt[row_start:row_stop, column_start:column:stop]
    return result.tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    mt = np.array(matrix)
    mt[row_start:row_stop, column_start:column:stop] = value
    return mt.tolist()

def matrix_vector_product(matrix, vector):
    mt = np.array(matrix)
    vr = np.array(vector)
    res = mt @ vr
    return res.tolist()

def matrix_multiply(left, right):
    l = np.array(left)
    r = np.array(right)
    res = l @ r
    return res.tolist()

def transpose_matrix(matrix):
    mt = np.array(matrix)
    res = mt.T
    return res.tolist()

def solve_system(matrix, vector):
    mt = np.array(matrix)
    vr = np.array(vector)
    res = np.round(np.linalg.solve(mt, vr), 6)
    return res.tolist()

def tensor_channel_mean(tensor):
    tr = np.array(tensor)
    res = tr.mean(axis=-1)
    return res.tolist()

def point_distance(first, second):
    f = np.array(first)
    s = np.array(second)
    res = round(np.linalg.norm(f - s), 6)
    return res.tolist()
