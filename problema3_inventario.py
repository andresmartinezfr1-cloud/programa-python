# Problema 3 - Fase 5 - Fundamentos de Programación
# Autor: William Andres Vidal Martinez
# Inventario - Cantidad a pedir

def cantidad_a_pedir(stock_actual, stock_minimo):
    # Si hay menos de lo mínimo, se pide lo que falta
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    # Si hay suficiente, no se pide nada
    else:
        return 0

# Matriz: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Arroz x 10kg", 8, 20],
    ["A002", "Aceite x 1L", 25, 15],
    ["A003", "Azucar x 5kg", 5, 12],
    ["A004", "Leche x 1L", 30, 30],
    ["A005", "Harina x 5kg", 0, 10],
    ["A006", "Cafe x 500g", 18, 20],
]

print("=== LISTA DE REABASTECIMIENTO ===")

# Ciclo para revisar todos los artículos
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedir = cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{nombre} - Cantidad a pedir: {pedir}")

print("Fin del programa")