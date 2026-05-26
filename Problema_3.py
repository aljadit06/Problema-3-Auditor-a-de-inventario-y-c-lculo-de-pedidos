# Problema 3: Auditoría de inventario y cálculo de pedidos

# Matriz de artículos:
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["IT-001", "Sensor LiDAR", 4, 10],
    ["IT-002", "Motor Brushless", 15, 12],
    ["IT-003", "Batería 12V", 2, 8],
    ["IT-004", "Controlador PWM", 9, 9],
    ["IT-005", "Cable USB-C", 20, 25]
]

# Función para determinar cuánto pedir de un artículo
def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Lista para almacenar los pedidos
pedidos = []

# Recorrer la matriz y calcular pedidos
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = cantidad_a_pedir(stock_actual, stock_minimo)

    if pedido > 0:
        pedidos.append([nombre, pedido])

# Imprimir la lista de pedidos
print("Lista de pedidos:")
for pedido in pedidos:
    print(f"- {pedido[0]}: pedir {pedido[1]} unidades")