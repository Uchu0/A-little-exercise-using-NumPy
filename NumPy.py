import numpy as np

# Sistema de ecuaciones:
# 2x + y = 5
# x + 3y = 6

# Matriz de coeficientes
A = np.array([[2, 1], [1, 3]])

# Vector de términos independientes
b = np.array([5, 6])

# Resolver el sistema
solucion = np.linalg.solve(A, b)
print(f"Solución del sistema: x = {solucion[0]}, y = {solucion[1]}")