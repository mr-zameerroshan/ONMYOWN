class pseudoinverse:
    def __init__(self, matrix):
        self.matrix = matrix

    def compute(self):
        # Compute the pseudoinverse using NumPy
        import numpy as np
        return np.linalg.pinv(self.matrix)