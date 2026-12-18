def mostrarMenu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")
def leer_opcion():
    opcionValida = 2
    opcionElegida = 0
    while opcionValida == 2:
        try:
            opcionElegida = int(input("Ingrese opción: "))
            if 1 <= opcionElegida <= 6:
                opcionValida = 1
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcionElegida

def buscar_codigo(diccionario, codigo):
    codigoBuscado = codigo.strip().upper()
    for claveActual in diccionario:
        if claveActual.upper() == codigoBuscado:
            return True
    return False

def unidades_categoria(herramientas, bodega, categoria):
    categoriaBuscada = categoria.strip().lower()
    totalUnidades = 0
    for codigoItem, datosItem in herramientas.items():
        if datosItem[1].lower() == categoriaBuscada:
            if buscar_codigo(bodega, codigoItem):
                totalUnidades += bodega[codigoItem][1]
    print(f"El total de unidades disponibles es: {totalUnidades}")

def busqueda_precio(herramientas, bodega, p_min, p_max):
    listaEncontradas = []
    for codigoItem, datosBodega in bodega.items():
        precioActual = datosBodega[0]
        unidadesActuales = datosBodega[1]
        if p_min <= precioActual <= p_max and unidadesActuales != 0:
            if buscar_codigo(herramientas, codigoItem):
                nombreItem = herramientas[codigoItem][0]
                listaEncontradas.append(f"{nombreItem}--{codigoItem}")

    if len(listaEncontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        listaEncontradas.sort(key=str.lower)
        print(f"Las herramientas encontradas son: {listaEncontradas}")


def actualizar_precio(bodega, codigo, nuevo_precio):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(bodega, codigoNormalizado):
        bodega[codigoNormalizado][0] = nuevo_precio
        return True
    return False

def validarCodigo(codigo):
    if len(codigo.strip()) > 0:
        return True
    return False

def validarNombre(nombre):
    if len(nombre.strip()) > 0:
        return True
    return False

def validarCategoria(categoria):
    if len(categoria.strip()) > 0:
        return True
    return False

def validarSubcategoria(subcategoria):
    if len(subcategoria.strip()) > 0:
        return True
    return False

def validarMarca(marca):
    if len(marca.strip()) > 0:
        return True
    return False

def validarPaisOrigen(paisOrigen):
    if len(paisOrigen.strip()) > 0:
        return True
    return False

def validarEsElectrica(esElectrica):
    respuestaLimpiada = esElectrica.strip().lower()
    return respuestaLimpiada == "s" or respuestaLimpiada == "n"

def validarPrecio(precio):
    return precio > 0

def validarUnidades(unidades):
    return unidades >= 0

def agregar_herramienta(
    herramientas,
    bodega,
    codigo,
    nombre,
    categoria,
    subcategoria,
    marca,
    pais_origen,
    es_electrica,
    precio,
    unidades,
):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoNormalizado) or buscar_codigo(bodega, codigoNormalizado):
        return False

    datosHerramienta = []
    datosHerramienta.append(nombre)
    datosHerramienta.append(categoria)
    datosHerramienta.append(subcategoria)
    datosHerramienta.append(marca)
    datosHerramienta.append(pais_origen)
    datosHerramienta.append(es_electrica)
    herramientas[codigoNormalizado] = datosHerramienta

    datosBodega = []
    datosBodega.append(precio)
    datosBodega.append(unidades)
    bodega[codigoNormalizado] = datosBodega

    return True

def eliminar_herramienta(herramientas, bodega, codigo):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoNormalizado) and buscar_codigo(bodega, codigoNormalizado):
        herramientas.pop(codigoNormalizado)
        bodega.pop(codigoNormalizado)
        return True
    return False

def main():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True],
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4],
    }

    ejecutarMenu = 2
    while ejecutarMenu == 2:
        mostrarMenu()
        opcionMenu = leer_opcion()

        if opcionMenu == 1:
            categoriaConsulta = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoriaConsulta)

        elif opcionMenu == 2:
            rangoValido = 2
            precioMinimo = 0
            precioMaximo = 0
            while rangoValido == 2:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                        print(
                            "El precio mínimo debe ser mayor o igual a cero "
                            "y menor o igual al precio máximo"
                        )
                    else:
                        rangoValido = 1
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)

        elif opcionMenu == 3:
            repetirActualizacion = 2
            while repetirActualizacion == 2:
                codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()

                precioValido = 2
                nuevoPrecio = 0
                while precioValido == 2:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if nuevoPrecio > 0:
                            precioValido = 1
                        else:
                            print("El precio debe ser un número entero mayor que cero")
                    except ValueError:
                        print("Debe ingresar un valor entero")

                if actualizar_precio(bodega, codigoIngresado, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuestaValida = 2
                while respuestaValida == 2:
                    continuarActualizacion = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if continuarActualizacion == "s":
                        respuestaValida = 1
                    elif continuarActualizacion == "n":
                        respuestaValida = 1
                        repetirActualizacion = 1
                    else:
                        print("Debe ingresar 's' o 'n'")

        elif opcionMenu == 4:
            datosValidos = True
            nombreItem = ""
            categoriaItem = ""
            subcategoriaItem = ""
            marcaItem = ""
            paisOrigen = ""
            esElectricaBooleano = False
            precioItem = 0
            unidadesItem = 0

            codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
            if not validarCodigo(codigoIngresado):
                print("Error: el código no puede estar vacío ni contener solo espacios.")
                datosValidos = False

            if datosValidos:
                nombreItem = input("Ingrese nombre: ").strip()
                if not validarNombre(nombreItem):
                    print("Error: el nombre no puede estar vacío ni contener solo espacios.")
                    datosValidos = False

            if datosValidos:
                categoriaItem = input("Ingrese categoría: ").strip()
                if not validarCategoria(categoriaItem):
                    print("Error: la categoría no puede estar vacía ni contener solo espacios.")
                    datosValidos = False

            if datosValidos:
                subcategoriaItem = input("Ingrese subcategoría: ").strip()
                if not validarSubcategoria(subcategoriaItem):
                    print("Error: la subcategoría no puede estar vacía ni contener solo espacios.")
                    datosValidos = False

            if datosValidos:
                marcaItem = input("Ingrese marca: ").strip()
                if not validarMarca(marcaItem):
                    print("Error: la marca no puede estar vacía ni contener solo espacios.")
                    datosValidos = False

            if datosValidos:
                paisOrigen = input("Ingrese país de origen: ").strip()
                if not validarPaisOrigen(paisOrigen):
                    print("Error: el país de origen no puede estar vacío ni contener solo espacios.")
                    datosValidos = False

            if datosValidos:
                esElectricaTexto = input("¿Es eléctrica? (s/n): ").strip().lower()
                if not validarEsElectrica(esElectricaTexto):
                    print("Error: debe ingresar 's' o 'n'.")
                    datosValidos = False
                else:
                    esElectricaBooleano = esElectricaTexto == "s"

            if datosValidos:
                try:
                    precioItem = int(input("Ingrese precio: "))
                    if not validarPrecio(precioItem):
                        print("Error: el precio debe ser un número entero mayor que cero.")
                        datosValidos = False
                except ValueError:
                    print("Error: el precio debe ser un número entero.")
                    datosValidos = False

            if datosValidos:
                try:
                    unidadesItem = int(input("Ingrese unidades: "))
                    if not validarUnidades(unidadesItem):
                        print("Error: las unidades deben ser un número entero mayor o igual a cero.")
                        datosValidos = False
                except ValueError:
                    print("Error: las unidades deben ser un número entero.")
                    datosValidos = False

            if datosValidos:
                if agregar_herramienta(
                    herramientas,
                    bodega,
                    codigoIngresado,
                    nombreItem,
                    categoriaItem,
                    subcategoriaItem,
                    marcaItem,
                    paisOrigen,
                    esElectricaBooleano,
                    precioItem,
                    unidadesItem,
                ):
                    print("Herramienta agregada")
                else:
                    print("El código ya existe")

        elif opcionMenu == 5:
            codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
            if eliminar_herramienta(herramientas, bodega, codigoIngresado):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcionMenu == 6:
            print("Programa finalizado.")
            ejecutarMenu = 1

main()