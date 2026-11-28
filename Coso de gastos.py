OPCIONES_GASTO = {
    1: "Transporte",
    2: "Comidas",
    3: "Salidas",
    4: "Escuela",
    5: "Otros",
}


def mostrar_opciones_gasto():
    print("Selecciona el tipo de gasto:")
    for numero, nombre in OPCIONES_GASTO.items():
        print(f"  {numero}. {nombre}")


def pedir_tipo_gasto():
    while True:
        mostrar_opciones_gasto()
        try:
            opcion = int(input("Elige un número: "))
            if opcion in OPCIONES_GASTO:
                return OPCIONES_GASTO[opcion]
            print("Elige un número válido de la lista.")
        except ValueError:
            print("Ingresa solo un número.")


def agregar_gasto(gastos):
    tipo = pedir_tipo_gasto()

    while True:
        try:
            monto = float(input("Monto ($): "))
            if monto > 0:
                break
            print("El monto debe ser mayor a 0.")
        except ValueError:
            print("Ingresa un número válido.")

    gasto = {
        "descripcion": tipo,
        "categoria": tipo,
        "monto": monto,
    }
    gastos.append(gasto)
    print(f"-> Gasto guardado en '{tipo}' con éxito.")


def mostrar_gastos(gastos):
    if len(gastos) == 0:
        print("No hay gastos registrados.")
        return

    print("\n--- LISTA DE GASTOS ---")
    for i, gasto in enumerate(gastos, start=1):
        print(f"{i}. {gasto['descripcion']} | Categoría: {gasto['categoria']} | ${gasto['monto']:.2f}")


def filtrar_por_categoria(gastos):
    if len(gastos) == 0:
        print("No hay gastos registrados.")
        return

    categoria = pedir_tipo_gasto()
    encontrados = []

    for gasto in gastos:
        if gasto["categoria"] == categoria:
            encontrados.append(gasto)

    if len(encontrados) == 0:
        print(f"No hay gastos en {categoria}.")
        return

    print(f"\n--- GASTOS DE {categoria.upper()} ---")
    for i, gasto in enumerate(encontrados, start=1):
        print(f"{i}. {gasto['descripcion']} | ${gasto['monto']:.2f}")


def calcular_resumen(gastos):
    total = 0.0
    totales_categoria = {}

    for nombre in OPCIONES_GASTO.values():
        totales_categoria[nombre] = 0.0

    for gasto in gastos:
        monto = gasto["monto"]
        categoria = gasto["categoria"]
        total += monto
        totales_categoria[categoria] += monto

    print("\n--- RESUMEN DE GASTOS ---")
    print(f"Total general: ${total:.2f}")
    for categoria, subtotal in totales_categoria.items():
        print(f"- {categoria}: ${subtotal:.2f}")


def main():
    gastos = []

    while True:
        print("\n=== GESTOR DE GASTOS ===")
        print("1. Registrar gasto")
        print("2. Ver todos los gastos")
        print("3. Filtrar por categoría")
        print("4. Ver resumen total")
        print("5. Salir")

        try:
            opcion = int(input("Elige una opción: "))
        except ValueError:
            print("Ingresa un número del 1 al 5.")
            continue

        if opcion == 1:
            agregar_gasto(gastos)
        elif opcion == 2:
            mostrar_gastos(gastos)
        elif opcion == 3:
            filtrar_por_categoria(gastos)
        elif opcion == 4:
            calcular_resumen(gastos)
        elif opcion == 5:
            print("¡Hasta luego!")
            break
        else:
            print("Opción fuera de rango.")


main()