#Problema 5: Auditoría de Inventario
# autoria: Luis Peña
# Se requiere una herramienta para auditar el inventario 
# y decidir qué artículos necesitan ser reabastecidos. 
# La información se encuentra en una matriz: 
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido].

# cree la matriz inventario
inventario = [
[101, "camisas,", 70, 50],
[102, "pantalones,", 20, 50],
[103, "meidas,", 30, 50],
[104, "zapatos,", 25, 50],
[105, "corres,", 60, 50]
]

# cree la función calcular_pedido para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# aqui se muestra la lista de pedidos
print("")
print("BOUTIQUE LUIS PEÑA")
print("LISTA DE ELEMENTOS")
print("")

for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print(f"Código Articulo: {articulo[0]}, Nombre: {nombre} la cantidad a reabastecer es de: {cantidad_pedir}")
print("")