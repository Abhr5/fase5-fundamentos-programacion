"""
Fase 5 - Evaluacion Final POA | Fundamentos de Programacion (213022)
Problema 2: Aplicacion de promociones en menu de restaurante
Autor: Abraham Ospina Villa - CC 10338867021
Programa: Ingenieria en Inteligencia Artificial y Ciencia de Datos - UNAD CEAD Zipaquira
"""


def crear_menu_inicial():
    return [
        ["Churrasco a la parrilla", "Platos fuertes", 42000],
        ["Ajiaco santafereño", "Platos fuertes", 28000],
        ["Trucha al ajillo", "Platos fuertes", 36000],
        ["Empanadas criollas", "Entradas", 12000],
        ["Limonada de coco", "Bebidas", 11000],
        ["Jugo natural en leche", "Bebidas", 8500],
        ["Postre de natas", "Postres", 14000],
    ]


def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """
    Planteamiento: en lugar de calcular el 15% aparte y luego restarlo,
    multiplico directo por 0.85 cuando el producto coincide con la categoria
    buscada y supera el umbral establecido.
    """
    misma_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral_precio

    if misma_categoria and supera_umbral:
        return round(precio_base * 0.85, 2)
    else:
        return float(precio_base)


def leer_texto_obligatorio(mensaje):
    texto = ""
    while texto == "":
        texto = input(mensaje).strip()
        if texto == "":
            print("Este campo no puede quedar vacio.")
    return texto


def leer_numero_positivo(mensaje):
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = float(entrada)
            if valor > 0:
                return valor
            print("Ingresa un valor mayor a cero.")
        except ValueError:
            print("Dato no valido. Escribe un valor numerico.")


def agregar_producto(matriz_menu):
    print("\n--- Agregar producto al menu ---")
    nombre = leer_texto_obligatorio("Nombre del producto: ")
    categoria = leer_texto_obligatorio("Categoria (ej. Platos fuertes, Bebidas, Entradas, Postres): ")
    precio_base = leer_numero_positivo("Precio base ($): ")

    matriz_menu.append([nombre, categoria, precio_base])
    print(f"Producto '{nombre}' agregado correctamente.\n")


def mostrar_informe_promociones(matriz_menu, categoria_objetivo, umbral_precio):
    print("\n===============================================================================")
    print("               INFORME DE PROMOCIONES DEL MENU DEL RESTAURANTE")
    print(f"   Promocion activa: 15% dto. en '{categoria_objetivo}' mayores a ${umbral_precio:,.0f}")
    print("===============================================================================")
    print(f"{'Producto':<28} {'Categoria':<16} {'Precio Base':>13} {'Precio Final':>14}")
    print("-" * 79)

    productos_con_descuento = 0

    for fila in matriz_menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio)

        etiqueta_promo = ""
        if precio_final < precio_base:
            productos_con_descuento += 1
            etiqueta_promo = " (-15%)"

        print(f"{nombre:<28} {categoria:<16} ${precio_base:>12,.0f} ${precio_final:>12,.0f}{etiqueta_promo}")

    print("-" * 79)
    print(f"Total productos revisados: {len(matriz_menu)} | Con promocion aplicada: {productos_con_descuento}")
    print("===============================================================================\n")


def iniciar_sistema():
    matriz_menu = crear_menu_inicial()
    categoria_objetivo = "Platos fuertes"
    umbral_precio = 30000
    opcion = ""

    while opcion != "4":
        print("Menu - Gestion de Promociones (Abraham Ospina Villa)")
        print(f"Regla actual: 15% de descuento en '{categoria_objetivo}' > ${umbral_precio:,.0f}")
        print("1. Mostrar informe de precios base y precios finales")
        print("2. Cambiar categoria objetivo y umbral de descuento")
        print("3. Agregar un nuevo producto al menu")
        print("4. Salir")
        opcion = input("Elige una opcion (1-4): ").strip()

        if opcion == "1":
            mostrar_informe_promociones(matriz_menu, categoria_objetivo, umbral_precio)
        elif opcion == "2":
            categoria_objetivo = leer_texto_obligatorio("Nueva categoria objetivo: ")
            umbral_precio = leer_numero_positivo("Nuevo precio umbral ($): ")
            print("Parametros de promocion actualizados.\n")
        elif opcion == "3":
            agregar_producto(matriz_menu)
        elif opcion == "4":
            print("Programa finalizado.")
        else:
            print("Opcion no valida. Intenta con 1, 2, 3 o 4.\n")


if __name__ == "__main__":
    iniciar_sistema()