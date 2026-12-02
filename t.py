indice_a = [0, 1, 2, 3, 4]
indice_b = [0, 2, 2, 3, 4]
indice_c = [0, 3, 1, 2, 4]

print(f"Índice inicial: {indice_a.index[0]}")
# El índice inicial debe ser 0
assert indice_a.index[0] == 0, 'El índice inicial no comienza en 0'

print(f"Índice final: {indice_a.index[-1]}")
# El índice final debe coincidir con la cantidad de datos
assert indice_a.index[-1] == indice_a.shape[0]-1, (
    f"Se esperaba un índice final de {indice_a.shape[0] - 1}, "
    f"pero se obtuvo {indice_a.index[-1]}"
)