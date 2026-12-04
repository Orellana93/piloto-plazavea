import os
from datetime import datetime
import random

# ============================================================================
# CONSTANTES DE CONFIGURACIÓN
# ============================================================================
ARCHIVO_CATALOGO = "catalogo.txt"
SEPARADOR = "|"
STOCK_MINIMO = 10
PRODUCTOS_POR_PAGINA = 15


# ============================================================================
# 1. FUNCIONES DE VALIDACIÓN 
# ============================================================================
def validar_codigo(texto):
    """Valida que el código sea alfanumérico, de 4 a 12 caracteres y en mayúsculas."""
    codigo = texto.strip().upper()
    if len(codigo) < 4 or len(codigo) > 12:
        return False, "El código debe tener entre 4 y 12 caracteres."
    if not codigo.isalnum():
        return False, "El código solo debe contener letras y números (sin espacios ni símbolos)."
    return True, codigo


def validar_descripcion(texto):
    """Valida que la descripción no esté vacía ni contenga el carácter separador '|'."""
    descripcion = texto.strip()
    if len(descripcion) == 0:
        return False, "La descripción no puede estar vacía."
    if SEPARADOR in descripcion:
        return False, f"La descripción no puede contener el carácter '{SEPARADOR}'."
    return True, descripcion


def validar_cantidad(texto):
    """Valida que la cantidad sea un número entero mayor o igual a 0."""
    texto_limpio = texto.strip()
    if not texto_limpio.isdigit():
        return False, "La cantidad debe ser un número entero mayor o igual a 0."
    cantidad = int(texto_limpio)
    return True, cantidad


def validar_precio(texto):
    """Valida que el precio sea un número decimal mayor que 0 (acepta coma o punto)."""
    texto_limpio = texto.strip().replace(",", ".")
    try:
        precio = float(texto_limpio)
    except ValueError:
        return False, "El precio debe ser un número válido (ejemplo: 12.50)."
    if precio <= 0:
        return False, "El precio debe ser mayor que 0."
    return True, round(precio, 2)


# ============================================================================
# 2. FUNCIONES DE PERSISTENCIA CON ARCHIVOS TXT 
# ============================================================================
def generar_catalogo_inicial(ruta_archivo, total_productos=1200):
    """
    Genera un archivo de texto estructurado con 1,200 productos simulados
    para pruebas operativas de la tienda piloto.
    """
    categorias = [
        ("Arroz", ["Costeño", "Valle Norte", "Paisana", "Faraón"], ["1 kg", "5 kg", "750 g"], 4.20, 26.50),
        ("Aceite Vegetal", ["Primor", "Cocinero", "Cil", "Ideal"], ["900 ml", "1 L", "1.8 L"], 7.50, 21.90),
        ("Leche Evaporada", ["Gloria", "Ideal", "Pura Vida", "Laive"], ["170 g", "400 g", "Pack x6"], 2.40, 25.80),
        ("Azúcar Rubia", ["Cartavio", "Dulfina", "Paramonga", "Laredo"], ["1 kg", "2 kg", "5 kg"], 3.90, 22.00),
        ("Fideos", ["Don Vittorio", "Molitalia", "Lavaggi", "Nicolini"], ["250 g", "500 g", "1 kg"], 2.20, 9.80),
        ("Yogurt", ["Gloria", "Laive", "Danlac", "Milkito"], ["500 g", "1 L", "1.8 L"], 4.80, 14.90),
        ("Detergente", ["Bolívar", "Ace", "Ariel", "Opal"], ["500 g", "1 kg", "2.6 kg"], 6.50, 38.90),
        ("Café Instantáneo", ["Nescafé", "Altomayo", "Kirma", "Cafetal"], ["50 g", "170 g", "200 g"], 6.90, 42.50),
        ("Agua Mineral", ["San Luis", "San Mateo", "Cielo", "Loa"], ["625 ml", "1 L", "2.5 L"], 1.50, 5.20),
        ("Jabón de Tocador", ["Dove", "Protex", "Nivea", "Palmolive"], ["90 g", "Pack x3", "Pack x6"], 2.80, 19.90),
        ("Salsa de Tomate", ["Pomarola", "Alacena", "Molitalia", "Fanny"], ["160 g", "200 g", "400 g"], 2.30, 8.90),
        ("Avena", ["Quaker", "Santa Catalina", "3 Ositos", "Grano de Oro"], ["250 g", "500 g", "1 kg"], 3.10, 13.50),
    ]
    presentaciones_extra = ["Clásico", "Premium", "Económico", "Light", "Familiar"]

    random.seed(42)  # Semilla fija para reproducir las mismas pruebas
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        for i in range(1, total_productos + 1):
            codigo = f"PV{i:04d}"
            nombre, marcas, tamanos, p_min, p_max = categorias[(i - 1) % len(categorias)]
            marca = marcas[(i // len(categorias)) % len(marcas)]
            tamano = tamanos[(i // 3) % len(tamanos)]
            linea_extra = presentaciones_extra[(i // 5) % len(presentaciones_extra)]
            descripcion = f"{nombre} {marca} {linea_extra} {tamano}"
            cantidad = random.randint(0, 150)
            precio = round(random.uniform(p_min, p_max), 2)
            archivo.write(f"{codigo}{SEPARADOR}{descripcion}{SEPARADOR}{cantidad}{SEPARADOR}{precio:.2f}\n")


def cargar_catalogo(ruta_archivo):
    """
    Lee el archivo de texto estructurado y carga los registros en 4 arreglos paralelos.
    Retorna: (codigos, descripciones, cantidades, precios, lineas_invalidas)
    """
    codigos = []
    descripciones = []
    cantidades = []
    precios = []
    lineas_invalidas = 0

    if not os.path.exists(ruta_archivo):
        return codigos, descripciones, cantidades, precios, lineas_invalidas

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea == "":
                continue
            partes = linea.split(SEPARADOR)
            if len(partes) != 4:
                lineas_invalidas += 1
                continue

            ok_c, cod = validar_codigo(partes[0])
            ok_d, desc = validar_descripcion(partes[1])
            ok_q, cant = validar_cantidad(partes[2])
            ok_p, prec = validar_precio(partes[3])

            if ok_c and ok_d and ok_q and ok_p and (cod not in codigos):
                codigos.append(cod)
                descripciones.append(desc)
                cantidades.append(cant)
                precios.append(prec)
            else:
                lineas_invalidas += 1

    return codigos, descripciones, cantidades, precios, lineas_invalidas


def guardar_catalogo(ruta_archivo, codigos, descripciones, cantidades, precios):
    """Guarda los 4 arreglos paralelos en el archivo de texto con formato estructurado."""
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        for i in range(len(codigos)):
            linea = f"{codigos[i]}{SEPARADOR}{descripciones[i]}{SEPARADOR}{cantidades[i]}{SEPARADOR}{precios[i]:.2f}\n"
            archivo.write(linea)


# ============================================================================
# 3. OPERACIONES SOBRE ARREGLOS PARALELOS 
# ============================================================================
def buscar_por_codigo(codigos, codigo_buscado):
    """Búsqueda secuencial de un código. Retorna su índice o -1 si no existe."""
    objetivo = codigo_buscado.strip().upper()
    for i in range(len(codigos)):
        if codigos[i] == objetivo:
            return i
    return -1


def buscar_por_descripcion(codigos, descripciones, cantidades, precios, texto_buscado):
    """Búsqueda textual parcial (sin distinguir mayúsculas/minúsculas) en descripciones."""
    palabra = texto_buscado.strip().lower()
    indices_encontrados = []
    for i in range(len(descripciones)):
        if palabra in descripciones[i].lower():
            indices_encontrados.append(i)
    return indices_encontrados


def registrar_producto(codigos, descripciones, cantidades, precios, codigo, descripcion, cantidad, precio):
    """Valida e inserta un nuevo producto al final de los 4 arreglos paralelos."""
    ok_c, cod_v = validar_codigo(codigo)
    if not ok_c:
        return False, cod_v

    if buscar_por_codigo(codigos, cod_v) != -1:
        return False, f"Ya existe un producto registrado con el código {cod_v}."

    ok_d, desc_v = validar_descripcion(descripcion)
    if not ok_d:
        return False, desc_v

    ok_q, cant_v = validar_cantidad(cantidad)
    if not ok_q:
        return False, cant_v

    ok_p, prec_v = validar_precio(precio)
    if not ok_p:
        return False, prec_v

    codigos.append(cod_v)
    descripciones.append(desc_v)
    cantidades.append(cant_v)
    precios.append(prec_v)
    return True, f"Producto {cod_v} registrado correctamente."


def actualizar_producto(codigos, descripciones, cantidades, precios, codigo, nueva_cantidad, nuevo_precio):
    """Actualiza la cantidad y/o el precio de un producto existente."""
    pos = buscar_por_codigo(codigos, codigo)
    if pos == -1:
        return False, f"No se encontró el producto con código {codigo.strip().upper()}."

    cant_final = cantidades[pos]
    prec_final = precios[pos]

    if nueva_cantidad.strip() != "":
        ok_q, valor_q = validar_cantidad(nueva_cantidad)
        if not ok_q:
            return False, valor_q
        cant_final = valor_q

    if nuevo_precio.strip() != "":
        ok_p, valor_p = validar_precio(nuevo_precio)
        if not ok_p:
            return False, valor_p
        prec_final = valor_p

    cantidades[pos] = cant_final
    precios[pos] = prec_final
    return True, f"Producto {codigos[pos]} actualizado correctamente."


def eliminar_producto(codigos, descripciones, cantidades, precios, codigo):
    """Elimina un producto de los 4 arreglos paralelos manteniendo la alineación."""
    pos = buscar_por_codigo(codigos, codigo)
    if pos == -1:
        return False, f"No se encontró el producto con código {codigo.strip().upper()}."

    cod_eliminado = codigos.pop(pos)
    descripciones.pop(pos)
    cantidades.pop(pos)
    precios.pop(pos)
    return True, f"Producto {cod_eliminado} eliminado correctamente."


# ============================================================================
# 4. ALGORITMO DE ORDENAMIENTO POR SELECCIÓN 
# ============================================================================
def ordenar_catalogo_seleccion(codigos, descripciones, cantidades, precios, criterio):
    """
    Ordena los 4 arreglos paralelos simultáneamente usando el algoritmo
    de Ordenamiento por Selección (Selection Sort).
    Criterios disponibles: 'precio', 'stock', 'descripcion', 'codigo'.
    """
    n = len(codigos)
    for i in range(n - 1):
        indice_min = i
        for j in range(i + 1, n):
            es_menor = False
            if criterio == "precio":
                es_menor = precios[j] < precios[indice_min]
            elif criterio == "stock":
                es_menor = cantidades[j] < cantidades[indice_min]
            elif criterio == "descripcion":
                es_menor = descripciones[j].lower() < descripciones[indice_min].lower()
            elif criterio == "codigo":
                es_menor = codigos[j] < codigos[indice_min]

            if es_menor:
                indice_min = j

        # Intercambiamos la posición i con indice_min en las 4 listas paralelas
        if indice_min != i:
            codigos[i], codigos[indice_min] = codigos[indice_min], codigos[i]
            descripciones[i], descripciones[indice_min] = descripciones[indice_min], descripciones[i]
            cantidades[i], cantidades[indice_min] = cantidades[indice_min], cantidades[i]
            precios[i], precios[indice_min] = precios[indice_min], precios[i]


# ============================================================================
# 5. VISUALIZACIÓN Y REPORTES CON FECHA/HORA 
# ============================================================================
def imprimir_encabezado_tabla():
    print(f"{'CÓDIGO':<10} {'DESCRIPCIÓN':<45} {'STOCK':>7} {'PRECIO S/':>11}")
    print("-" * 76)


def listar_productos(codigos, descripciones, cantidades, precios, pagina):
    """Muestra los productos por páginas para facilitar la lectura de 1,200 registros."""
    total = len(codigos)
    if total == 0:
        print("El catálogo se encuentra vacío.")
        return

    total_paginas = (total + PRODUCTOS_POR_PAGINA - 1) // PRODUCTOS_POR_PAGINA
    if pagina < 1 or pagina > total_paginas:
        print(f"Página fuera de rango. Debe elegir entre 1 y {total_paginas}.")
        return

    inicio = (pagina - 1) * PRODUCTOS_POR_PAGINA
    fin = min(inicio + PRODUCTOS_POR_PAGINA, total)

    print(f"\n--- LISTADO DEL CATÁLOGO (Página {pagina} de {total_paginas}) ---")
    imprimir_encabezado_tabla()
    for i in range(inicio, fin):
        print(f"{codigos[i]:<10} {descripciones[i]:<45} {cantidades[i]:>7} {precios[i]:>11.2f}")
    print(f"Mostrando registros {inicio + 1} al {fin} de {total} productos.")


def mostrar_reporte_operativo(codigos, descripciones, cantidades, precios):
    """Calcula y muestra indicadores clave de inventario con sello de fecha y hora."""
    fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    total = len(codigos)

    print("\n============================================================================")
    print(f" REPORTE OPERATIVO DE INVENTARIO - PLAZA VEA ({fecha_actual})")
    print("============================================================================")

    if total == 0:
        print("No hay productos registrados en el catálogo.")
        return

    total_unidades = 0
    valor_inventario = 0.0
    sin_stock = 0
    stock_bajo = 0
    pos_caro = 0
    pos_barato = 0

    for i in range(total):
        total_unidades += cantidades[i]
        valor_inventario += cantidades[i] * precios[i]
        if cantidades[i] == 0:
            sin_stock += 1
        if cantidades[i] < STOCK_MINIMO:
            stock_bajo += 1
        if precios[i] > precios[pos_caro]:
            pos_caro = i
        if precios[i] < precios[pos_barato]:
            pos_barato = i

    print(f"Total de referencias activas : {total}")
    print(f"Total de unidades en stock   : {total_unidades:,}")
    print(f"Valor total del inventario   : S/ {valor_inventario:,.2f}")
    print(f"Productos sin stock (0)      : {sin_stock}")
    print(f"Productos con stock bajo (<{STOCK_MINIMO}): {stock_bajo}")
    print(f"Producto más caro            : {codigos[pos_caro]} - {descripciones[pos_caro]} (S/ {precios[pos_caro]:.2f})")
    print(f"Producto más barato          : {codigos[pos_barato]} - {descripciones[pos_barato]} (S/ {precios[pos_barato]:.2f})")


def mostrar_stock_bajo(codigos, descripciones, cantidades, precios):
    """Lista los primeros 20 productos con stock menor al mínimo operativo."""
    print(f"\n--- ALERTA DE STOCK BAJO (menos de {STOCK_MINIMO} unidades) ---")
    encontrados = []
    for i in range(len(codigos)):
        if cantidades[i] < STOCK_MINIMO:
            encontrados.append(i)

    if len(encontrados) == 0:
        print("No existen productos con stock bajo.")
        return

    imprimir_encabezado_tabla()
    for idx in encontrados[:20]:
        print(f"{codigos[idx]:<10} {descripciones[idx]:<45} {cantidades[idx]:>7} {precios[idx]:>11.2f}")
    if len(encontrados) > 20:
        print(f"... y {len(encontrados) - 20} productos adicionales con stock bajo.")


# ============================================================================
# 6. PRUEBAS AUTOMÁTICAS DE VALIDACIÓN 
# ============================================================================
def ejecutar_pruebas_sistema():
    """Ejecuta una batería de pruebas funcionales sobre un archivo temporal."""
    print("\n--- EJECUTANDO PRUEBAS DE VALIDACIÓN DEL MÓDULO ---")
    archivo_temp = "catalogo_prueba_temp.txt"
    c, d, q, p = [], [], [], []
    aprobadas = 0
    total_pruebas = 8

    # Prueba 1: Registro válido
    ok, _ = registrar_producto(c, d, q, p, "pv0001", "Arroz Costeño 1 kg", "50", "5.80")
    if ok and c[0] == "PV0001":
        print("[OK] P1: Registro válido y normalización de código a mayúsculas.")
        aprobadas += 1

    # Prueba 2: Rechazo de código duplicado
    ok, _ = registrar_producto(c, d, q, p, "PV0001", "Duplicado", "10", "4.00")
    if not ok and len(c) == 1:
        print("[OK] P2: Rechazo correcto de código duplicado.")
        aprobadas += 1

    # Prueba 3: Rechazo de precio negativo y cantidad decimal
    ok1, _ = registrar_producto(c, d, q, p, "PV0002", "Aceite 1 L", "10", "-8.50")
    ok2, _ = registrar_producto(c, d, q, p, "PV0002", "Aceite 1 L", "2.5", "8.50")
    if not ok1 and not ok2:
        print("[OK] P3: Validación de precio negativo y cantidad no entera.")
        aprobadas += 1

    # Prueba 4: Registro con coma decimal y búsqueda
    ok, _ = registrar_producto(c, d, q, p, "PV0002", "Leche Gloria 400 g", "25", "4,20")
    registrar_producto(c, d, q, p, "PV0003", "Azúcar Cartavio 1 kg", "5", "3.90")
    pos = buscar_por_codigo(c, "pv0002")
    if ok and pos == 1 and p[pos] == 4.20:
        print("[OK] P4: Aceptación de coma decimal y búsqueda secuencial.")
        aprobadas += 1

    # Prueba 5: Ordenamiento por Selección (por precio ascendente)
    ordenar_catalogo_seleccion(c, d, q, p, "precio")
    if p == [3.90, 4.20, 5.80] and c == ["PV0003", "PV0002", "PV0001"]:
        print("[OK] P5: Ordenamiento por Selección manteniendo arreglos paralelos alineados.")
        aprobadas += 1

    # Prueba 6: Actualización parcial (solo stock)
    ok, _ = actualizar_producto(c, d, q, p, "PV0003", "18", "")
    pos3 = buscar_por_codigo(c, "PV0003")
    if ok and q[pos3] == 18 and p[pos3] == 3.90:
        print("[OK] P6: Actualización parcial conservando el precio original.")
        aprobadas += 1

    # Prueba 7: Persistencia en archivo TXT (guardar y recargar)
    guardar_catalogo(archivo_temp, c, d, q, p)
    c2, d2, q2, p2, inv = cargar_catalogo(archivo_temp)
    if c2 == c and d2 == d and q2 == q and p2 == p and inv == 0:
        print("[OK] P7: Persistencia en archivo TXT verificada (guardar y recargar).")
        aprobadas += 1

    # Prueba 8: Eliminación manteniendo alineación
    ok, _ = eliminar_producto(c2, d2, q2, p2, "PV0002")
    if ok and len(c2) == len(d2) == len(q2) == len(p2) == 2:
        print("[OK] P8: Eliminación de producto conservando alineación de arreglos.")
        aprobadas += 1

    if os.path.exists(archivo_temp):
        os.remove(archivo_temp)

    print(f"Resultado final: {aprobadas}/{total_pruebas} pruebas aprobadas.")


# ============================================================================
# 7. MENÚ PRINCIPAL 
# ============================================================================
def menu_principal():
    # Si el archivo no existe, se generan automáticamente las 1,200 referencias del caso
    if not os.path.exists(ARCHIVO_CATALOGO):
        print(f"No se encontró '{ARCHIVO_CATALOGO}'. Generando catálogo inicial de 1,200 productos...")
        generar_catalogo_inicial(ARCHIVO_CATALOGO, 1200)

    codigos, descripciones, cantidades, precios, invalidas = cargar_catalogo(ARCHIVO_CATALOGO)
    print(f"Catálogo cargado desde '{ARCHIVO_CATALOGO}': {len(codigos)} productos activos.")
    if invalidas > 0:
        print(f"Aviso: se omitieron {invalidas} líneas con formato inválido.")

    while True:
        print("\n================ CATÁLOGO PLAZA VEA - TIENDA PILOTO ================")
        print("1. Listar productos (paginado)")
        print("2. Buscar producto por código")
        print("3. Buscar productos por palabra en la descripción")
        print("4. Registrar nuevo producto")
        print("5. Actualizar cantidad y/o precio")
        print("6. Eliminar producto")
        print("7. Ordenar catálogo (Algoritmo de Selección)")
        print("8. Reporte operativo y alertas de stock bajo")
        print("9. Ejecutar pruebas automáticas de validación")
        print("0. Guardar y salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            pag_txt = input("Ingrese el número de página: ").strip()
            if pag_txt.isdigit():
                listar_productos(codigos, descripciones, cantidades, precios, int(pag_txt))
            else:
                print("Debe ingresar un número de página válido.")

        elif opcion == "2":
            cod = input("Ingrese el código del producto (ej. PV0001): ")
            pos = buscar_por_codigo(codigos, cod)
            if pos == -1:
                print("Producto no encontrado.")
            else:
                imprimir_encabezado_tabla()
                print(f"{codigos[pos]:<10} {descripciones[pos]:<45} {cantidades[pos]:>7} {precios[pos]:>11.2f}")

        elif opcion == "3":
            texto = input("Ingrese palabra clave a buscar (ej. Arroz, Gloria): ")
            indices = buscar_por_descripcion(codigos, descripciones, cantidades, precios, texto)
            if len(indices) == 0:
                print("No se encontraron coincidencias.")
            else:
                print(f"Se encontraron {len(indices)} coincidencias (mostrando hasta 15):")
                imprimir_encabezado_tabla()
                for idx in indices[:15]:
                    print(f"{codigos[idx]:<10} {descripciones[idx]:<45} {cantidades[idx]:>7} {precios[idx]:>11.2f}")

        elif opcion == "4":
            cod = input("Código (4 a 12 caracteres alfanuméricos): ")
            desc = input("Descripción del producto: ")
            cant = input("Cantidad disponible (entero >= 0): ")
            prec = input("Precio de venta S/ (mayor a 0): ")
            ok, msg = registrar_producto(codigos, descripciones, cantidades, precios, cod, desc, cant, prec)
            print(msg)
            if ok:
                guardar_catalogo(ARCHIVO_CATALOGO, codigos, descripciones, cantidades, precios)

        elif opcion == "5":
            cod = input("Código del producto a actualizar: ")
            pos = buscar_por_codigo(codigos, cod)
            if pos == -1:
                print("Producto no encontrado.")
            else:
                print(f"Actual: {descripciones[pos]} | Stock: {cantidades[pos]} | Precio: S/ {precios[pos]:.2f}")
                nueva_cant = input("Nueva cantidad (deje vacío para mantener): ")
                nuevo_prec = input("Nuevo precio S/ (deje vacío para mantener): ")
                ok, msg = actualizar_producto(codigos, descripciones, cantidades, precios, cod, nueva_cant, nuevo_prec)
                print(msg)
                if ok:
                    guardar_catalogo(ARCHIVO_CATALOGO, codigos, descripciones, cantidades, precios)

        elif opcion == "6":
            cod = input("Código del producto a eliminar: ")
            ok, msg = eliminar_producto(codigos, descripciones, cantidades, precios, cod)
            print(msg)
            if ok:
                guardar_catalogo(ARCHIVO_CATALOGO, codigos, descripciones, cantidades, precios)

        elif opcion == "7":
            print("Criterios de ordenamiento:")
            print("  a) Por precio (menor a mayor)")
            print("  b) Por stock disponible (menor a mayor)")
            print("  c) Por descripción (A - Z)")
            print("  d) Por código (A - Z)")
            sub = input("Elija criterio (a/b/c/d): ").strip().lower()
            mapa = {"a": "precio", "b": "stock", "c": "descripcion", "d": "codigo"}
            if sub in mapa:
                criterio = mapa[sub]
                inicio = datetime.now()
                ordenar_catalogo_seleccion(codigos, descripciones, cantidades, precios, criterio)
                duracion = (datetime.now() - inicio).total_seconds()
                guardar_catalogo(ARCHIVO_CATALOGO, codigos, descripciones, cantidades, precios)
                print(f"Catálogo ordenado por '{criterio}' en {duracion:.3f} segundos y guardado.")
                listar_productos(codigos, descripciones, cantidades, precios, 1)
            else:
                print("Criterio no válido.")

        elif opcion == "8":
            mostrar_reporte_operativo(codigos, descripciones, cantidades, precios)
            mostrar_stock_bajo(codigos, descripciones, cantidades, precios)

        elif opcion == "9":
            ejecutar_pruebas_sistema()

        elif opcion == "0":
            guardar_catalogo(ARCHIVO_CATALOGO, codigos, descripciones, cantidades, precios)
            print(f"Catálogo guardado en '{ARCHIVO_CATALOGO}'. Sesión finalizada.")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
