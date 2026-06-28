import numpy as np

# Exempeldata: veckor efter start (x) och motsvarande värden (y)
x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]) # veckor
y = np.array([97.7, 97.7, 97.1, 96.1, 97.8, 96.2, 96.1, 96, 95.6, 93.8, 92.6, 92.6, 92.7, 92.4, 92.8, 94.3]) # mätvärden

# Skapa A-matrisen [x, 1]
A = np.vstack([x, np.ones(len(x))]).T
b = y

# Lös normalekvationen (A^T * A) * x = A^T * b
k, m = np.linalg.inv(A.T @ A) @ A.T @ b

print(f"Trendlinje: y = {k:.2f}x + {m:.2f}")
