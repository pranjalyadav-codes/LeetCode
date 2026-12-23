import numpy as np
class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        a = np.array(matrix)
        return a.T.tolist()