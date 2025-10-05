# datos
def datos(Cursor):
    x = 81
    print(Cursor.POS(x, 3)+"Práctica 10")
    print(Cursor.POS(x, 4)+"Sección D03")
    print(Cursor.POS(x, 5)+"Equipo 04")
    print(Cursor.POS(x, 6)+"Waldo Benítez Rubén Antonio")
    print(Cursor.POS(x, 7)+"Zambrano Gonzales Angel Alexis")
    print(Cursor.POS(x, 8)+"Soto Barragan Ronny Haziel")
    print(Cursor.POS(x, 9)+"Gonzalez Gonzalez Gael Ivan\n")


# aquí comienza la práctica

# preingreso de información
def json_crear(os, funcionamiento, json):

    ruta = os.getcwd()
    contenido = os.listdir(ruta)

    for archivo in contenido:
        if os.path.isfile(os.path.join(ruta, archivo)) and archivo.endswith('.json'):
            funcionamiento.append(archivo)

    # preingreso

    A = {}

    A['perfiles'] = [{"nombre": "admin", "salario":"0","contratacion":"20/11/2022","ID": "000000", "contrasena": "123456"},
         {"nombre": "Waldo Benítez Ruben Antonio", "salario":"2700","contratacion":"17/08/2004","ID": "190703", "contrasena": "170804"}]

    A['productos'] = [{"producto": "Taladro", "cantidad": "5", "precio": "550", "ID":"12121"},
         {"producto": "Tornillo", "cantidad": "32", "precio": "12", "ID":"12312"},
         {"producto": "Tuerca", "cantidad": "48", "precio": "8", "ID":"19406"},
         {"producto": "Manguera", "cantidad": "12", "precio": "199", "ID":"78451"},
         {"producto": "Voltimetro", "cantidad": "5", "precio": "1299", "ID":"12347"}]

    A['empresa'] = [{"nombre": "Ferreteria Pancho", "teléfono": "3310678434", "correo": "ferrepancho@gmail.com"}]

    A['cajero'] = [{"dinero": "2500", "corte":"4000", "ganado":"0", "establecer":"2000"}]

    A['carrito'] = [{"total": "0", "cambio":"0"}]

    A['venta'] = []

    A['ticket'] = [{"ticket": "0"}]

    A['vendido'] = []

    if "d03-p10-equipo-04.json" not in funcionamiento:
        with open("d03-p10-equipo-04.json", "w") as file:
            json.dump(A, file, indent=4)

# para validar la sesión y llamar bibliotecas
def programa():
    from colorama import Cursor, Fore, Back
    from msvcrt import getch
    import os
    import json
    from datetime import datetime

    funcionamiento = []
    x = 10
    y = 4


    json_crear(os, funcionamiento, json)

    print("Coloque en ventana completa el programa antes de iniciar, entonces presione ENTER")
    input()

    encendido = True
    while encendido:

        # convirtiendo fecha
        datetime = datetime.now()
        # letreros 23
        letreros = {1: "INGRESO AL SISTEMA", 2: "Usuario", 3: "Contraseña", 4: "Ingreso incorrecto o inexistente",
                    5: "ESC: SALIR", 6: "ENTER: REINTENTAR", 7: "ESC: REINGRESAR USUARIO", 8: f"Venta {datetime}",
                    9: "ADMINISTRACIÓN", 10: "Empleados", 11: "Productos", 12: "Venta", 13: "Empresa", 14: "Salir",
                    15: "¿Qué acción desea hacer? ", 16: " <-----", 17: "ENTER: INGRESAR USUARIO", 18: "Edición de datos",
                    19: "Dinero en caja", 20: "Cambiar nombre", 21: "Cambiar teléfono", 22: "Cambiar correo", 23: "ENTER: ACEPTAR",
                    24:f"{datetime}"}

        limpiar(os)
        pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)

        sesión = []
        verdad = []
        sí = 'sí'

        procesador(Cursor, Fore, x, y, Back, letreros, os, json, sesión, getch, sí, verdad)
        limpiar(os)
        if sí in verdad:
            if '000000' in sesión:
                administración(Cursor, Fore, x, y, Back, letreros, os, getch, json,sesión)
                limpiar(os)
            else:
                venta(Cursor, Fore, x, y, Back, letreros, os, getch, json, sesión)
                limpiar(os)
        else:
            encendido = False


def pantalla_ingreso(Cursor, Fore, x, y, Back, letreros):
    marco_blanco(Cursor, Fore, x, y)
    print(Cursor.POS(x-1, y + 8) + Back.WHITE + Fore.BLACK + letreros[1].center(71))
    print(Cursor.POS(x-1, y + 12) + Back.WHITE + Fore.BLACK + letreros[2].rjust(27))
    print(Cursor.POS(x-1, y + 14) + Back.WHITE + Fore.BLACK + letreros[3].rjust(27))
    print(Cursor.POS(x-1 + 28, y + 12) + Fore.BLACK + str('█'*24))
    print(Cursor.POS(x-1 + 28, y + 14) + Fore.BLACK + str('█'*24))
    datos(Cursor)

# pantalla de administración
def pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador):
    if contador == 0:
        marco_cyan_fondo(Cursor, Fore, x, y)
    elif contador == 1:
        marco_rojo_fondo(Cursor, Fore, x, y)
    elif contador == 2:
        marco_verde_fondo(Cursor, Fore, x, y)
    elif contador == 3:
        marco_morado_fondo(Cursor, Fore, x, y)
    elif contador == 4:
        marco_amarillo_fondo(Cursor, Fore, x, y)

    marco_blanco(Cursor, Fore, x, y)
    print(Cursor.POS(x - 1, y + 4) + Back.WHITE + Fore.BLACK + letreros[9].center(70))
    print(Cursor.POS(x + 29, y + 6) + Back.WHITE + Fore.BLACK + letreros[10].center(9))
    print(Cursor.POS(x + 29, y + 8) + Back.WHITE + Fore.BLACK + letreros[11].center(9))
    print(Cursor.POS(x + 29, y + 10) + Back.WHITE + Fore.BLACK + letreros[12].center(9))
    print(Cursor.POS(x + 29, y + 12) + Back.WHITE + Fore.BLACK + letreros[13].center(9))
    print(Cursor.POS(x + 29, y + 14) + Back.WHITE + Fore.BLACK + letreros[14].center(9))
    print(Cursor.POS(x + 18, y + 18) + Back.WHITE + Fore.BLACK + letreros[15].center(25) + f"[{letreros[10+contador]}]")

# sobre los empleados
def pantalla_empleados(Cursor, Fore, x , y, Back, letreros):
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_cyan_fondo(Cursor, Fore, x-4, y+1)
    print(Cursor.POS(x - 1, y + 2) + Back.CYAN + Fore.BLACK + letreros[10].upper().center(70))
    print(Cursor.POS(x + 24, y + 6) + Back.CYAN + Fore.BLACK + "Dar de Alta".center(19))
    print(Cursor.POS(x + 24, y + 8) + Back.CYAN + Fore.BLACK + "Dar de Baja".center(19))
    print(Cursor.POS(x + 24, y + 10) + Back.CYAN + Fore.BLACK + "Buscar Empleado".center(19))
    print(Cursor.POS(x + 24, y + 12) + Back.CYAN + Fore.BLACK + "Listar Empleados".center(19))
    print(Cursor.POS(x + 24, y + 14) + Back.CYAN + Fore.BLACK + "Cambiar contraseñas".center(19))
    print(Cursor.POS(x + 24, y + 16) + Back.CYAN + Fore.BLACK + "Salir".center(19))

def empleados_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir2, os, getch):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    activar = 0
    activar5 = 0
    valor = True
    z = {}
    y1 = 4

    try:
        # dar de alta
        if elegir2 == 0:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                romper = 0
                print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "AGREGANDO NUEVO PERFIL".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.CYAN + Fore.BLACK + "Escriba la nueva ID del empleado:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                nuevaID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['perfiles']:
                    if nuevaID == i['ID'] or nuevaID == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.CYAN + Fore.BLACK + "No puede repetir una ID o dejar vacío el campo")
                        print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                romper = 1
                                valor = False
                                break
                        if romper == 1:
                            break
                    else:
                        activar = 1
                if valor == False:
                    break
                if activar == 1:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "AGREGANDO NUEVO PERFIL".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.CYAN + Fore.BLACK + "Nombre del empleado:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    nombre = str(input(Cursor.POS(x + 32, y + 14)))
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "AGREGANDO NUEVO PERFIL".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.CYAN + Fore.BLACK + "Salario del empleado:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    salario = str(input(Cursor.POS(x + 32, y + 14)))
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "AGREGANDO NUEVO PERFIL".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.CYAN + Fore.BLACK + "Fecha de contratación:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    contratacion = str(input(Cursor.POS(x + 32, y + 14)))
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "AGREGANDO NUEVO PERFIL".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.CYAN + Fore.BLACK + "Contraseña para el sistema:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    contra = str(input(Cursor.POS(x + 32, y + 14)))
                    z['nombre'] = nombre
                    z['salario'] = salario
                    z['contratacion'] = contratacion
                    z['ID'] = nuevaID
                    z['contrasena'] = contra
                    ingreso['perfiles'].append(z.copy())
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "Se ha dado de alta exitosamente".center(70))
                    print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                            activar = 1
                            break
                    valor = False


        # dar de baja
        if elegir2 == 1:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                romper = 0
                print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "DAR DE BAJA PERFIL".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.CYAN + Fore.BLACK + "Escriba la ID a dar de baja:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                bajaID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['perfiles']:
                    if bajaID == '000000' or bajaID == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.CYAN + Fore.BLACK + "No puede eliminar esa ID")
                        print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                valor = False
                                romper = 1
                                break

                    if romper == 1:
                        break
                if valor == False:
                    break

                for i in ingreso['perfiles']:
                    if bajaID == i['ID']:
                        Nombre = i['nombre']
                        z['nombre'] = i['nombre']
                        z['salario'] = i['salario']
                        z['contratacion'] = i['contratacion']
                        z['ID'] = i['ID']
                        z['contrasena'] = i['contrasena']
                        ingreso['perfiles'].remove(z.copy())
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK +  f"Se eliminó a {Nombre}".center(70))
                        print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                                activar = 1
                                break
                        valor = False

                if valor == False:
                    break

                print(Cursor.POS(x + 3, y + 16) + Back.CYAN + Fore.BLACK + "ID no encontrada")
                print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                while True:
                    tecla = getch()
                    if tecla == b'\x1b':
                        valor = False
                        break

        # buscar empleado
        if elegir2 == 2:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "BUSCAR PERFIL".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.CYAN + Fore.BLACK + "Escriba la ID a buscar:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                buscarID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['perfiles']:
                    if buscarID == i['ID']:
                        activar5 = 1
                        valor = False
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x + 3, y + 10) + Back.CYAN + Fore.BLACK + "ID ENCONTRADA")
                        print(Cursor.POS(x, y + 12) + Back.CYAN + Fore.BLACK + f"ID: {i['ID']}, Nombre: {i['nombre']}".center(70))
                        print(Cursor.POS(x, y + 14) + Back.CYAN + Fore.BLACK + f"Salario: {i['salario']}, Contratacion: {i['contratacion']}, Contraseña: {i['contrasena']}".center(70))
                        print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                if activar5 == 1:
                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                            break

                if activar5 == 0:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x + 3, y + 10) + Back.CYAN + Fore.BLACK + "ID NO ENCONTRADA")
                    print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])

                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break

        # listar empleados
        if elegir2 == 3:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y+1) + Fore.BLACK + Back.CYAN + "LISTA DE EMPLEADOS".center(70))
                print(Cursor.POS(x + 3, y + 26) + Back.CYAN + Fore.BLACK + letreros[5])
                contar = 0
                for i in ingreso['perfiles']:
                    contar += 1
                    print(Cursor.POS(x, y1 + 2) + Back.CYAN + Fore.BLACK + (f"{contar}. [ID: {i['ID']}, Nombre: {i['nombre']}"))
                    print(Cursor.POS(x + 4, y1 + 3) + Back.CYAN + Fore.BLACK + f"Salario: {i['salario']}, Contratacion: {i['contratacion']}, Contraseña: {i['contrasena']}]")
                    y1 += 2
                while True:
                    entrada = getch()
                    if entrada == b'\x1b':
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                        valor = False
                        break
        # cambiar contraseña
        if elegir2 == 4:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 10) + Back.CYAN + Fore.BLACK + "CAMBIAR CONTRASEÑA".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.CYAN + Fore.BLACK + "Escriba la ID para cambiar:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                cambiarcontra = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['perfiles']:
                    if cambiarcontra == i['ID']:
                        activar = 1
                        valor = False
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 10) + Fore.BLACK + Back.CYAN + "ENCONTRADO:".center(70))
                        print(Cursor.POS(x, y + 12) + Fore.BLACK + Back.CYAN + f"ID: {i['ID']}, Nombre: {i['nombre']}, Contraseña: {i['contrasena']}".center(70))
                        print(Cursor.POS(x + 3, y + 14) + Back.CYAN + Fore.BLACK +  "Modifique la Contraseña ")
                        print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                        contra = str(input(Cursor.POS(x + 42, y + 14)))
                        i['contrasena'] = contra
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 10) + Fore.BLACK + Back.CYAN + "CONTRASEÑA MODIFICADA:".center(70))
                        print(Cursor.POS(x, y + 12) + Fore.BLACK + Back.CYAN + f"ID: {i['ID']}, Nombre: {i['nombre']}, Contraseña: {i['contrasena']}".center(70))
                        print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])

                if activar == 1:
                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                            break

                if activar == 0:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_cyan_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Fore.BLACK + Back.CYAN + "SIN RESULTADOS".center(70))
                    print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_cyan_fondo(Cursor, Fore, x, y)
                            break
                    valor = False

    except:
        empleados_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir2, os, getch)

    if activar == 1:
        with open("d03-p10-equipo-04.json", 'w') as file:
            json.dump(ingreso, file, indent=4)

    limpiar(os)
    pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
    if elegir2 == 0:
        print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Dar de Alta".center(19) + letreros[16])
    if elegir2 == 1:
        print(Cursor.POS(x + 24, y + 8) + Back.WHITE + Fore.BLACK + "Dar de Baja".center(19) + letreros[16])
    if elegir2 == 2:
        print(Cursor.POS(x + 24, y + 10) + Back.WHITE + Fore.BLACK + "Buscar Empleado".center(19) + letreros[16])
    if elegir2 == 3:
        print(Cursor.POS(x + 24, y + 12) + Back.WHITE + Fore.BLACK + "Listar Empleados".center(19) + letreros[16])
    if elegir2 == 4:
        print(Cursor.POS(x + 24, y + 14) + Back.WHITE + Fore.BLACK + "Cambiar contraseñas".center(19) + letreros[16])

# sobre los productos
def pantalla_productos(Cursor, Fore, x, y, Back, letreros):
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
    print(Cursor.POS(x - 1, y + 2) + Back.RED + Fore.BLACK + letreros[11].upper().center(70))
    print(Cursor.POS(x + 24, y + 6) + Back.RED + Fore.BLACK + "Agregar".center(19))
    print(Cursor.POS(x + 24, y + 8) + Back.RED + Fore.BLACK + "Eliminar".center(19))
    print(Cursor.POS(x + 24, y + 10) + Back.RED + Fore.BLACK + "Buscar Producto".center(19))
    print(Cursor.POS(x + 24, y + 12) + Back.RED + Fore.BLACK + "Listar Productos".center(19))
    print(Cursor.POS(x + 24, y + 14) + Back.RED + Fore.BLACK + "Devoluciones".center(19))
    print(Cursor.POS(x + 24, y + 16) + Back.RED + Fore.BLACK + "Salir".center(19))

def productos_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir3, os, getch):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    activar = 0
    activar5 = 0
    saltar = 0
    valor = True
    z = {}
    y1 = 4
    y2 = 4

    try:
        # dar de alta
        if elegir3 == 0:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                romper = 0
                print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "AGREGAR A ALMACEN O REGISTRAR PRODUCTO".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.RED + Fore.BLACK + "Escriba la ID del producto:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                nuevaID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['productos']:
                    if nuevaID == i['ID']:
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 8) + Back.RED + Fore.BLACK +  "Agregando cantidad a producto ya existente".center(70))
                        print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + f"ID: {i['ID']}, Producto: {i['producto']}".center(70))
                        print(Cursor.POS(x, y + 12) + Back.RED + Fore.BLACK + f"Precio: {i['precio']}, Cantidad: {i['cantidad']}".center(70))
                        print(Cursor.POS(x + 3, y + 14) + Back.RED + Fore.BLACK + "Cantidad a agregar:")
                        print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                        cantidadnueva = int(input(Cursor.POS(x + 42, y + 14)))
                        if cantidadnueva <= 0:
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            print(Cursor.POS(x + 3, y + 16) + Back.RED + Fore.BLACK + f"No puede añadir {cantidadnueva}")
                            print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                            while True:
                                tecla = getch()
                                if tecla == b'\x1b':
                                    valor = False
                                    break
                            break
                        else:
                            cantidadalmacen = i['cantidad']
                            cantidadalmacen = int(cantidadalmacen)
                            i['cantidad'] = str(cantidadalmacen+cantidadnueva)
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + f"ID: {i['ID']}, Producto: {i['producto']}".center(70))
                            print(Cursor.POS(x, y + 12) + Back.RED + Fore.BLACK + f"Precio: {i['precio']}, Cantidad: {i['cantidad']}".center(70))
                            print(Cursor.POS(x, y + 8) + Back.RED + Fore.BLACK + "Se ha actualizado el inventario".center(70))
                            print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                            while True:
                                tecla = getch()
                                if tecla == b'\x1b':
                                    romper = 1
                                    activar = 1
                                    valor = False
                                    break
                            if romper == 1:
                                break

                        print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                romper = 1
                                valor = False
                                break
                        if romper == 1:
                            break

                if valor == False:
                    break

                for i in ingreso['productos']:
                    if nuevaID == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.RED + Fore.BLACK + "No puede dejar vacío el campo")
                        print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                romper = 1
                                valor = False
                                break
                        if romper == 1:
                            break
                    else:
                        activar5 = 1

                if valor == False:
                    break

                if activar5 == 1:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "AGREGANDO NUEVO PRODUCTO".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.RED + Fore.BLACK + "Nombre del producto:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    producto = str(input(Cursor.POS(x + 32, y + 14)))
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "AGREGANDO NUEVO PRODUCTO".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.RED + Fore.BLACK + "Precio del producto:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    precio = str(input(Cursor.POS(x + 32, y + 14)))
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "AGREGANDO NUEVO PRODUCTO".center(70))
                    print(Cursor.POS(x + 3, y + 14) + (Back.RED + Fore.BLACK + "Cantidad del producto:"))
                    print(Cursor.POS(x + 31, y + 14) + Fore.BLACK + str('█' * 34))
                    cantidad = str(input(Cursor.POS(x + 32, y + 14)))
                    z['producto'] = producto
                    z['cantidad'] = cantidad
                    z['precio'] = precio
                    z['ID'] = nuevaID
                    ingreso['productos'].append(z.copy())
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "Se ha dado de alta exitosamente".center(70))
                    print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            activar = 1
                            break
                    valor = False

        # dar de baja
        if elegir3 == 1:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "DAR DE BAJA PRODUCTO".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.RED + Fore.BLACK + "Escriba la ID a dar de baja:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                bajaID = str(input(Cursor.POS(x + 42, y + 14)))
                if bajaID == "":
                    print(Cursor.POS(x + 3, y + 16) + Back.RED + Fore.BLACK + "Introduce un dato válido")
                    print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\x1b':
                            valor = False
                            break

                if valor == False:
                    break

                for i in ingreso['productos']:
                    if bajaID == i['ID']:
                        Producto = i['producto']
                        z['producto'] = i['producto']
                        z['cantidad'] = i['cantidad']
                        z['precio'] = i['precio']
                        z['ID'] = i['ID']
                        ingreso['productos'].remove(z.copy())
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + f"Se eliminó {Producto}".center(70))
                        print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                                activar = 1
                                break
                        valor = False

                if valor == False:
                    break

                if valor == True:
                    print(Cursor.POS(x + 3, y + 16) + Back.CYAN + Fore.BLACK + "ID no encontrada")
                    print(Cursor.POS(x + 3, y + 20) + Back.CYAN + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\x1b':
                            valor = False
                            break

        # buscar producto
        if elegir3 == 2:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "BUSCAR PRODUCTO".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.RED + Fore.BLACK + "Escriba la ID a buscar:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                buscarID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['productos']:
                    if buscarID == i['ID']:
                        activar5 = 1
                        valor = False
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x + 3, y + 10) + Back.RED + Fore.BLACK + "ID ENCONTRADA")
                        print(Cursor.POS(x, y + 12) + Back.RED + Fore.BLACK + f"ID: {i['ID']}, Producto: {i['producto']}".center(70))
                        print(Cursor.POS(x,y + 14) + Back.RED + Fore.BLACK + f"Precio: {i['precio']}, Cantidad: {i['cantidad']}".center(70))
                        print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])
                if activar5 == 1:
                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            break

                if activar5 == 0:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x + 3, y + 10) + Back.RED + Fore.BLACK + "ID NO ENCONTRADA")
                    print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])

                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break

        # listar producto
        if elegir3 == 3:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 1) + Fore.BLACK + Back.RED + "LISTA DE PRODUCTOS".center(70))
                print(Cursor.POS(x + 3, y + 26) + Back.RED + Fore.BLACK + letreros[5])
                contar = 0
                for i in ingreso['productos']:
                    contar += 1
                    print(Cursor.POS(x, y1 + 2) + Back.RED + Fore.BLACK + (f"{contar}. [ID: {i['ID']}, Producto: {i['producto']}"))
                    print(Cursor.POS(x + 4,y1 + 3) + Back.RED + Fore.BLACK + f"Precio: {i['precio']}, Cantidad: {i['cantidad']}]")
                    y1 += 2
                while True:
                    entrada = getch()
                    if entrada == b'\x1b':
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                        valor = False
                        break

        # devoluciones
        if elegir3 == 4:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                romper = 0
                print(Cursor.POS(x, y + 10) + Back.RED + Fore.BLACK + "BUSCAR TICKET".center(70))
                print(Cursor.POS(x + 3, y + 14) + Back.RED + Fore.BLACK + "Escriba la ID a buscar:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                TicketID = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['vendido']:
                    for i in ingreso['vendido']:
                        if TicketID == i['ticket']:
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            print(Cursor.POS(x, y2 + 2) + Back.RED + Fore.BLACK + f"Número de ticket: {i['ticket']}".center(70))
                            print(Cursor.POS(x, y2 + 3) + Back.RED + Fore.BLACK + f"Empresa: {i['nombreE']}".center(70))
                            print(Cursor.POS(x, y2 + 4) + Back.RED + Fore.BLACK + f"Celular: {i['celular']}".center(70))
                            print(Cursor.POS(x, y2 + 5) + Back.RED + Fore.BLACK + f"Correo: {i['correo']}".center(70))
                            print(Cursor.POS(x, y2 + 6) + Back.RED + Fore.BLACK + f"Fecha de ticket: {i['día']}".center(70))
                            print(Cursor.POS(x, y2 + 7) + Back.RED + Fore.BLACK + f"ID: {i['IDE']} Empleado: {i['nombreP']}".center(70))
                            break

                    for i in ingreso['vendido']:
                        if TicketID == i['ticket']:
                            print(Cursor.POS(x, y2 + 9) + Back.RED + Fore.BLACK + f"Producto: {i['producto']} Cantidad: {i['cantidad']} Precio:  {i['precio']} ID: {i['ID']}".center(70))
                            y2 += 1
                    for i in ingreso['vendido']:
                        if TicketID == i['ticket']:
                            print(Cursor.POS(x, y2 + 12) + Back.RED + Fore.BLACK + f"TOTAL: {i['total']}".center(70))
                            print(Cursor.POS(x, y2 + 13) + Back.RED + Fore.BLACK + f"CAMBIO A DEVOLVER: {i['cambio']}".center(70))
                            print(Cursor.POS(x + 3, y + 24) + Back.RED + Fore.BLACK + letreros[5])
                            break

                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            activar5 = 1
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break

                if activar5 == 0:
                    limpiar(os)
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                    print(Cursor.POS(x + 3, y + 10) + Back.RED + Fore.BLACK + "ID NO ENCONTRADA")
                    print(Cursor.POS(x + 3, y + 20) + Back.RED + Fore.BLACK + letreros[5])

                    while True:
                        entrada = getch()
                        if entrada == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_rojo_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break



    except:
        productos_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir3, os, getch)

    if activar == 1:
        with open('d03-p10-equipo-04.json','w') as file:
            json.dump(ingreso,file,indent=4)

    limpiar(os)
    pantalla_productos(Cursor, Fore, x, y, Back, letreros)
    if elegir3 == 0:
        print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Agregar".center(19) + letreros[16])
    if elegir3 == 1:
        print(Cursor.POS(x + 24, y + 8) + Back.WHITE + Fore.BLACK + "Eliminar".center(19) + letreros[16])
    if elegir3 == 2:
        print(Cursor.POS(x + 24, y + 10) + Back.WHITE + Fore.BLACK + "Buscar Producto".center(19) + letreros[16])
    if elegir3 == 3:
        print(Cursor.POS(x + 24, y + 12) + Back.WHITE + Fore.BLACK + "Listar Productos".center(19) + letreros[16])
    if elegir3 == 4:
        print(Cursor.POS(x + 24, y + 14) + Back.WHITE + Fore.BLACK + "Devoluciones".center(19) + letreros[16])

# sobre las ventas
def pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    Empleado = sesión[0]
    Empleado = str(Empleado)

    for i in ingreso['perfiles']:
        if Empleado == i['ID']:
            Nombre = i['nombre']
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
    y1 = 4
    for i in ingreso['venta']:
        print(Cursor.POS(x + 1, y1 + 5) + Back.GREEN + Fore.BLACK + f"{i['producto']} - {i['cantidad']} - ${i['precio']} - ID: {i['ID']}")
        y1 +=1
    for i in ingreso['carrito']:
        total = i['total']
        print(Cursor.POS(x + 1, y1 + 5) + Back.GREEN + Fore.BLACK + "TOTAL: " + total)
    print(Cursor.POS(x-1, y + 2) + Back.GREEN + Fore.BLACK + letreros[8].upper().center(70))
    print(Cursor.POS(x - 1, y + 3) + Back.GREEN + Fore.BLACK + f"Está atendiendo: {Empleado} - {Nombre}".upper().center(70))
    print(Cursor.POS(x + 42, y + 8) + Back.GREEN + Fore.BLACK + "Agregar al carrito".center(16))
    print(Cursor.POS(x + 42, y + 10) + Back.GREEN + Fore.BLACK + "Efectuar venta".center(16))
    print(Cursor.POS(x + 42, y + 14) + Back.GREEN + Fore.BLACK + "Quitar del carrito".center(16))
    print(Cursor.POS(x + 42, y + 16) + Back.GREEN + Fore.BLACK + "Cancelar venta".center(16))
    print(Cursor.POS(x + 42, y + 20) + Back.GREEN + Fore.BLACK + letreros[14].center(16))

# sobre al momento de vender
def vender_empresa(Cursor, Fore, x, y, Back, letreros, json, contador5, os, getch, sesión):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    activar = 0
    saltar = 0
    artículos = 0
    valor = True
    y2 = 4
    z = {}

    try:
        # agregar al carrito
        if contador5 == 0:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                print(Cursor.POS(x, y + 10) + Back.GREEN + Fore.BLACK + "AGREGANDO AL CARRITO".center(70))
                print(Cursor.POS(x + 1, y + 14) + Back.GREEN + Fore.BLACK + "INGRESE EL CÓDIGO DEL PRODUCTO:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                códigoproducto = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['productos']:
                    if códigoproducto == i['ID']:
                        imprimir1 = (Cursor.POS(x, y + 10) + Back.GREEN + Fore.BLACK + f"Encontrado: NOM {i['producto']} - CANT {i['cantidad']} - $ {i['precio']} - ID {i['ID']}".center(70))
                        activar = 1
                        precio = i['precio']
                        precio = int(precio)
                        cantidadalmacen = i['cantidad']
                        cantidadalmacen = int(cantidadalmacen)

                if activar == 1:
                    marco_blanco_fondo(Cursor, Fore, x, y)
                    marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                    print(imprimir1)
                    print(Cursor.POS(x + 1, y + 14) + Back.GREEN + Fore.BLACK + "CANTIDAD AGREGAR AL CARRITO:")
                    print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                    cantidadproducto = int(input(Cursor.POS(x + 42, y + 14)))

                    if cantidadproducto <= 0:
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + f"No puede agregar {cantidadproducto} al carrito")
                        print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                activar = 0
                                break
                            elif tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                activar = 0
                                break

                    elif cantidadproducto > cantidadalmacen:
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "No hay cantidad suficiente en almacen")
                        print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                activar = 0
                                break
                            elif tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                activar = 0
                                break

                    else:
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Producto agregado al carrito")
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        for i in ingreso['venta']:
                            if códigoproducto == i['ID']:
                                cantidad = i['cantidad']
                                cantidad = int(cantidad)
                                i['cantidad'] = str(cantidad + cantidadproducto)
                                for i in ingreso['productos']:
                                    if códigoproducto == i['ID']:
                                        i['cantidad'] = str(cantidadalmacen - cantidadproducto)
                                saltar = 1

                        if saltar == 0:
                            for i in ingreso['productos']:
                                if códigoproducto == i['ID']:
                                    z['producto'] = i['producto']
                                    z['cantidad'] = str(cantidadproducto)
                                    z['precio'] = i['precio']
                                    z['ID'] = i['ID']
                                    ingreso['venta'].append(z.copy())
                                    i['cantidad'] = str(cantidadalmacen - cantidadproducto)

                        for i in ingreso['carrito']:
                            costo = i['total']
                            costo = int(costo)
                            i['total'] = str(costo+(precio*cantidadproducto))
                        valor = False
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                break
                else:
                    print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Producto no encontrado...")
                    print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                    print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\r':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                            break
                        elif tecla == b'\x1b':
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break

        # efectuar compra
        if contador5 == 1:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
            for i in ingreso['carrito']:
                a_pagar = int(i['total'])
            contareliminar = 0

            if a_pagar > 0:
                while valor:
                    print(Cursor.POS(x, y + 10) + Back.GREEN + Fore.BLACK + "EFECTUAR COMPRA".center(70))
                    print(Cursor.POS(x, y + 12) + Back.GREEN + Fore.BLACK + f"DINERO A RECIBIR {a_pagar}".center(70))
                    print(Cursor.POS(x + 1, y + 14) + Back.GREEN + Fore.BLACK + "INGRESE DINERO RECIBIDO:")
                    print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                    dinerorecibido = str(input(Cursor.POS(x + 42, y + 14)))
                    if dinerorecibido == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Ingrese un dato válido para pagar")
                        print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                break
                            elif tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                break
                        if valor == False:
                            break
                    for i in ingreso['cajero']:
                        dinerocaja = int(i['dinero'])
                    dinerorecibido = int(dinerorecibido)
                    cambiodinero = dinerorecibido - a_pagar
                    if dinerorecibido < a_pagar:
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Dinero recibido insuficiente para pagar")
                        print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                break
                            elif tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                break
                        if valor == False:
                            break
                    elif cambiodinero > dinerocaja:
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Dinero en caja insuficiente para hacer cambio")
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                break
                        if valor == False:
                            break
                    else:
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Dinero recibido suficiente para pagar")
                        print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + "ENTER: CONTINUAR")
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                crearticket = 1
                                break

                            elif tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                valor = False
                                break
                        if valor == False:
                            break
                    # creando el ticket
                    if crearticket == 1:
                        for t in ingreso['ticket']:
                            Ticket1 = int(t['ticket'])
                            t['ticket'] = str(Ticket1 + 1)
                            Ticket = str(t['ticket'])
                            break
                        for e in ingreso['empresa']:
                            NombreE = e['nombre']
                            Celular = e['teléfono']
                            Correo = e['correo']

                        for p in ingreso['perfiles']:
                            ID = sesión[0]
                            if ID == p['ID']:
                                NombreP = p['nombre']
                        for c in ingreso['carrito']:
                            c['cambio'] = str(cambiodinero)
                            Cambio = c['cambio']
                            Total = c['total']

                        for v in ingreso['venta']:
                            z = {}
                            z['ticket'] = Ticket
                            z['nombreE'] = NombreE
                            z['celular'] = Celular
                            z['correo'] = Correo
                            z['día'] = letreros[24]
                            z['IDE'] = ID
                            z['nombreP'] = NombreP
                            z['ticket'] = Ticket
                            z['producto'] = v['producto']
                            z['cantidad'] = v['cantidad']
                            z['precio'] = v['precio']
                            z['ID'] = v['ID']
                            z['cambio'] = Cambio
                            z['total'] = Total
                            ingreso['vendido'].append(z.copy())

                        for c in ingreso['cajero']:
                            Total = int(Total)
                            Base = int(c['dinero'])
                            c['dinero'] = str(Base + Total)
                        for i in ingreso['venta']:
                            contareliminar += 1
                        for a in range(contareliminar):
                            for i in ingreso['venta']:
                                z = {}
                                z['producto'] = i['producto']
                                z['cantidad'] = i['cantidad']
                                z['precio'] = i['precio']
                                z['ID'] = i['ID']
                                ingreso['venta'].remove(z.copy())

                        for i in ingreso['carrito']:
                            i['total'] = str(0)
                            i['cambio'] = str(0)
                        for i in ingreso['vendido']:
                            for i in ingreso['vendido']:
                                if Ticket == i['ticket']:
                                    print(Cursor.POS(x, y2 + 2) + Back.GREEN + Fore.BLACK + f"Número de ticket: {i['ticket']}".center(70))
                                    print(Cursor.POS(x, y2 + 3) + Back.GREEN + Fore.BLACK + f"Empresa: {i['nombreE']}".center(70))
                                    print(Cursor.POS(x, y2 + 4) + Back.GREEN + Fore.BLACK + f"Celular: {i['celular']}".center(70))
                                    print(Cursor.POS(x, y2 + 5) + Back.GREEN + Fore.BLACK + f"Correo: {i['correo']}".center(70))
                                    print(Cursor.POS(x, y2 + 6) + Back.GREEN + Fore.BLACK + f"Fecha de ticket: {i['día']}".center(70))
                                    print(Cursor.POS(x, y2 + 7) + Back.GREEN + Fore.BLACK + f"ID: {i['IDE']} Empleado: {i['nombreP']}".center(70))
                                    break
                            for i in ingreso['vendido']:
                                if Ticket == i['ticket']:
                                    print(Cursor.POS(x, y2 + 9) + Back.GREEN + Fore.BLACK + f"Producto: {i['producto']} Cantidad: {i['cantidad']} Precio:  {i['precio']} ID: {i['ID']}".center(70))
                                    y2 += 1
                            for i in ingreso['vendido']:
                                if Ticket == i['ticket']:
                                    print(Cursor.POS(x, y2 + 12) + Back.GREEN + Fore.BLACK + f"TOTAL: {i['total']}".center(70))
                                    print(Cursor.POS(x, y2 + 13) + Back.GREEN + Fore.BLACK + f"CAMBIO A DEVOLVER: {i['cambio']}".center(70))
                                    break
                            break
                        print(Cursor.POS(x + 3, y + 26) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                activar = 1
                                valor = False
                                break
                        if valor == False:
                            break

        # quitar del carrito
        if contador5 == 2:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)

            while valor:

                print(Cursor.POS(x-1, y + 2) + Back.GREEN + Fore.BLACK + "QUITAR DEL CARRITO".center(70))
                y1 = 4
                for i in ingreso['venta']:
                    print(Cursor.POS(x, y1 + 4) + Back.GREEN + Fore.BLACK + f"{i['producto']} - {i['cantidad']} - ${i['precio']} - ID: {i['ID']}".center(70))
                    y1 += 1
                print(Cursor.POS(x + 1, y + 14) + Back.GREEN + Fore.BLACK + "INGRESE EL CÓDIGO DEL PRODUCTO:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                codigop = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['venta']:
                    producto = i['ID']
                    if codigop == producto:
                        cantidad5 = i['cantidad']
                        cantidad5 = int(cantidad5)
                        precio = i['precio']
                        precio = int(precio)
                        restartotal = (precio*cantidad5)
                        z = {}
                        z['producto'] = i['producto']
                        z['cantidad'] = i['cantidad']
                        z['precio'] = i['precio']
                        z['ID'] = i['ID']
                        for e in ingreso['productos']:
                            if producto == e['ID']:
                                cantidadrestante = e['cantidad']
                                cantidadrestante = int(cantidadrestante)
                                e['cantidad'] = str(cantidadrestante + cantidad5)
                        ingreso['venta'].remove(z.copy())

                        for i in ingreso['carrito']:
                            total = i['total']
                            total = int(total)
                            i['total'] = str(total - restartotal)
                            activar = 1
                            valor = False
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                        print(Cursor.POS(x, y + 10) + Back.GREEN + Fore.BLACK + "QUITAR DEL CARRITO".center(70))
                        print(Cursor.POS(x + 1, y + 14) + Back.GREEN + Fore.BLACK + "INGRESE EL CÓDIGO DEL PRODUCTO:")
                        print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                        print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "Producto eliminado del carrito")
                        print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\x1b':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                                break

                if activar == 0:
                    print(Cursor.POS(x + 3, y + 16) + Back.GREEN + Fore.BLACK + "El producto no está en el carrito...")
                    print(Cursor.POS(x + 3, y + 18) + Back.GREEN + Fore.BLACK + letreros[6])
                    print(Cursor.POS(x + 3, y + 20) + Back.GREEN + Fore.BLACK + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\r':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                            break
                        elif tecla == b'\x1b':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
                            valor = False
                            break

        # cancelar compra
        if contador5 == 3:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_verde_fondo(Cursor, Fore, x - 4, y + 1)
            contareliminar = 0

            while valor:

                for i in ingreso['venta']:
                    contareliminar +=1
                for a in range(contareliminar):
                    for i in ingreso['venta']:
                        producto = i['ID']
                        cantidad5 = i['cantidad']
                        cantidad5 = int(cantidad5)
                        z = {}
                        z['producto'] = i['producto']
                        z['cantidad'] = i['cantidad']
                        z['precio'] = i['precio']
                        z['ID'] = i['ID']
                        for e in ingreso['productos']:
                            if producto == e['ID']:
                                cantidadrestante = e['cantidad']
                                cantidadrestante = int(cantidadrestante)
                                e['cantidad'] = str(cantidadrestante + cantidad5)
                        ingreso['venta'].remove(z.copy())

                for i in ingreso['carrito']:
                    i['total'] = str(0)
                    i['cambio'] = str(0)
                    activar = 1
                    valor = False

    except:
        vender_empresa(Cursor, Fore, x, y, Back, letreros, json, contador5, os, getch, sesión)

    if activar == 1:
        with open("d03-p10-equipo-04.json", 'w') as file:
            json.dump(ingreso, file, indent=4)

    limpiar(os)
    pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
    if contador5 == 0:
        print(Cursor.POS(x + 42, y + 8) + Back.BLUE + Fore.WHITE + "Agregar al carrito".center(16) + letreros[16])
    if contador5 == 1:
        print(Cursor.POS(x + 42, y + 10) + Back.BLUE + Fore.WHITE + "Efectuar venta".center(16) + letreros[16])
    if contador5 == 2:
        print(Cursor.POS(x + 42, y + 14) + Back.BLUE + Fore.WHITE + "Quitar del carrito".center(16) + letreros[16])
    if contador5 == 3:
        print(Cursor.POS(x + 42, y + 16) + Back.BLUE + Fore.WHITE + "Cancelar venta".center(16) + letreros[16])

# sobre la empresa
def pantalla_empresa(Cursor, Fore, x, y, Back, letreros):
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
    print(Cursor.POS(x - 1, y + 2) + Back.MAGENTA + Fore.WHITE + letreros[13].upper().center(70))
    print(Cursor.POS(x + 26, y + 6) + Back.MAGENTA + Fore.WHITE + letreros[18].center(16))
    print(Cursor.POS(x + 26, y + 8) + Back.MAGENTA + Fore.WHITE + letreros[19].center(16))
    print(Cursor.POS(x + 26, y + 10) + Back.MAGENTA + Fore.WHITE + letreros[14].center(16))

# sobre la edición de la empresa
def pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
    print(Cursor.POS(x - 1, y + 2) + Back.MAGENTA + Fore.WHITE + letreros[13].upper().center(70))
    for i in ingreso['empresa']:
        print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Nombre: " + i['nombre'].center(16))
        print(Cursor.POS(x + 20, y + 8) + Back.MAGENTA + Fore.WHITE + "Teléfono: " + i['teléfono'].center(16))
        print(Cursor.POS(x + 18, y + 10) + Back.MAGENTA + Fore.WHITE + "Correo: " + i['correo'].center(16))
    print(Cursor.POS(x + 26, y + 14) + Back.MAGENTA + Fore.WHITE + letreros[20].center(16))
    print(Cursor.POS(x + 26, y + 16) + Back.MAGENTA + Fore.WHITE + letreros[21].center(16))
    print(Cursor.POS(x + 26, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[22].center(16))
    print(Cursor.POS(x + 26, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[14].center(16))


def edicion_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir1, getch, os):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    activar = 0
    valor = True

    # edición nombre
    if elegir1 == 0:
        limpiar(os)
        marco_blanco_fondo(Cursor, Fore, x, y)
        marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
        while valor:
            romper = 0
            for i in ingreso['empresa']:
                print(Cursor.POS(x + 20, y + 10) + Back.MAGENTA + Fore.WHITE + "Nombre: " + i['nombre'].center(16))
            print(Cursor.POS(x + 3, y + 14)+ Back.MAGENTA + Fore.WHITE + "Escriba el nuevo nombre de la empresa:")
            print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
            cambiarnombre = str(input(Cursor.POS(x + 42, y + 14)))
            for i in ingreso['empresa']:
                if cambiarnombre == i['nombre'] or cambiarnombre == "":
                    print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "No puede repetir el nombre de la empresa o dejar vacío el campo")
                    print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                    print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\r':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                            romper = 1
                            break
                        elif tecla == b'\x1b':
                            valor = False
                            break
                    if romper == 1:
                        break

                else:
                    activar = 1
            if activar == 1:
                i['nombre'] = cambiarnombre
                break

    # edición teléfono
    if elegir1 == 1:
        limpiar(os)
        marco_blanco_fondo(Cursor, Fore, x, y)
        marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
        while valor:
            romper = 0
            for i in ingreso['empresa']:
                print(Cursor.POS(x + 20, y + 10) + Back.MAGENTA + Fore.WHITE + "Teléfono: " + i['teléfono'].center(16))
            print(Cursor.POS(x + 1, y + 14) + Back.MAGENTA + Fore.WHITE + "Escriba el nuevo teléfono de la empresa:")
            print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
            cambiarteléfono = str(input(Cursor.POS(x + 42, y + 14)))
            for i in ingreso['empresa']:
                if cambiarteléfono == i['teléfono'] or cambiarteléfono == "":
                    print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "No puede repetir el teléfono de la empresa o dejar vacío el campo")
                    print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                    print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\r':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                            romper = 1
                            break
                        elif tecla == b'\x1b':
                            valor = False
                            break
                    if romper == 1:
                        break

                else:
                    activar = 1

            if activar == 1:
                i['teléfono'] = cambiarteléfono
                break
    # edición correo
    if elegir1 == 2:
        limpiar(os)
        marco_blanco_fondo(Cursor, Fore, x, y)
        marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
        while valor:
            romper = 0
            for i in ingreso['empresa']:
                print(Cursor.POS(x + 20, y + 10) + Back.MAGENTA + Fore.WHITE + "Correo: " + i['correo'].center(16))
            print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Escriba el nuevo correo de la empresa:")
            print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
            cambiarcorreo = str(input(Cursor.POS(x + 42, y + 14)))
            for i in ingreso['empresa']:
                if cambiarcorreo == i['correo'] or cambiarcorreo == "":
                    print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "No puede repetir el correo de la empresa o dejar vacío el campo")
                    print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                    print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                    while True:
                        tecla = getch()
                        if tecla == b'\r':
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                            romper = 1
                            break
                        elif tecla == b'\x1b':
                            valor = False
                            break
                    if romper == 1:
                        break

                else:
                    activar = 1
            if activar == 1:
                i['correo'] = cambiarcorreo
                break

    if activar == 1:
        with open("d03-p10-equipo-04.json", 'w') as file:
            json.dump(ingreso, file, indent=4)

    limpiar(os)
    pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
    if elegir1 == 0:
        print(Cursor.POS(x + 26, y + 14) + Back.BLUE + Fore.WHITE + letreros[20].center(16) + letreros[16])
    if elegir1 == 1:
        print(Cursor.POS(x + 26, y + 16) + Back.BLUE + Fore.WHITE + letreros[21].center(16) + letreros[16])
    if elegir1 == 2:
        print(Cursor.POS(x + 26, y + 18) + Back.BLUE + Fore.WHITE + letreros[22].center(16) + letreros[16])

# sobre el dinero en caja de la empresa
def pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    marco_blanco_fondo(Cursor, Fore, x, y)
    marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
    print(Cursor.POS(x - 1, y + 2) + Back.MAGENTA + Fore.WHITE + letreros[13].upper().center(70))
    for i in ingreso['cajero']:
        print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Dinero en caja: " + i['dinero'].center(16))
        print(Cursor.POS(x + 20, y + 8) + Back.MAGENTA + Fore.WHITE + "Corte de caja: " + i['corte'].center(16))
        print(Cursor.POS(x + 20, y + 10) + Back.MAGENTA + Fore.WHITE + "Dinero asegurado: " + i['ganado'].center(16))
    print(Cursor.POS(x + 19, y + 14) + Back.MAGENTA + Fore.WHITE + "Hacer corte de caja".center(23))
    print(Cursor.POS(x + 19, y + 16) + Back.MAGENTA + Fore.WHITE + "Límitar corte de caja".center(23))
    print(Cursor.POS(x + 19, y + 18) + Back.MAGENTA + Fore.WHITE + "Dinero mínimo en caja".center(23))
    print(Cursor.POS(x + 18, y + 20) + Back.MAGENTA + Fore.WHITE + "Ingresar dinero en caja".center(23))
    print(Cursor.POS(x + 26, y + 24) + Back.MAGENTA + Fore.WHITE + letreros[14].center(16))


def caja_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir1, getch, os):
    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)
    activar = 0
    valor = True

    try:
        # hacer corte de caja
        if elegir1 == 0:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                for i in ingreso['cajero']:
                    print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Dinero en caja: " + i['dinero'].center(16))
                print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "¿Confirmar corte de caja?")
                print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + letreros[5])
                print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[23])
                while True:
                    if activar == 1:
                        break
                    tecla = getch()
                    if tecla == b'\r':
                        for i in ingreso['cajero']:
                            dinero = int(i['dinero'])
                            corte = int(i['corte'])
                            establecer = int(i['establecer'])
                            obtenido = int(i['ganado'])
                            if dinero < corte:
                                print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "El dinero está dentro del rango aceptado")
                                print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + " "*20)
                                break
                            i['ganado'] = str(obtenido+(dinero - establecer))
                            i['dinero'] = str(establecer)
                            activar = 1
                            valor = False

                    elif tecla == b'\x1b':
                        valor = False
                        break


        # límitar corte de caja
        if elegir1 == 1:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                for i in ingreso['cajero']:
                    print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Corte de caja: " + i['corte'].center(16))
                print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Ingrese el nuevo corte de caja:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                cambiarcorte = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['cajero']:
                    if cambiarcorte == i['corte'] or cambiarcorte == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "No puede repetir el corte de caja o dejar vacío el campo")
                        print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                                activar1 = 1
                                break
                            elif tecla == b'\x1b':
                                valor = False
                                activar1 = 1
                                break
                        if activar1 == 1:
                            break
                    cambiarcorte = int(cambiarcorte)
                    establecido = int(i['establecer'])
                    if cambiarcorte <= establecido:
                        print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + f"No puede establecer el corte por debajo o igual de {establecido}")
                        print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                                activar1 = 1
                                break
                            elif tecla == b'\x1b':
                                valor = False
                                activar1 = 1
                                break
                        if activar1 == 1:
                            break

                    else:
                        activar = 1
                if activar == 1:
                    i['corte'] = str(cambiarcorte)
                    break

        # mínimo dinero a caja
        if elegir1 == 2:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                for i in ingreso['cajero']:
                    print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Dinero mínimo en caja: " + i['establecer'].center(16))
                print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Ingrese el nuevo mínimo en caja:")
                print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                cambiarmínimo = str(input(Cursor.POS(x + 42, y + 14)))
                for i in ingreso['cajero']:
                    if cambiarmínimo == i['establecer'] or cambiarmínimo == "":
                        print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "No puede repetir el mínimo de caja o dejar vacío el campo")
                        print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                                activar1 = 1
                                break
                            elif tecla == b'\x1b':
                                valor = False
                                activar1 = 1
                                break
                        if activar1 == 1:
                            break
                    cambiarmínimo = int(cambiarmínimo)
                    if cambiarmínimo < 0:
                        print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + f"No puede establecer el mínimo por debajo de 0")
                        print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                        print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                        while True:
                            tecla = getch()
                            if tecla == b'\r':
                                limpiar(os)
                                marco_blanco_fondo(Cursor, Fore, x, y)
                                marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                                activar1 = 1
                                break
                            elif tecla == b'\x1b':
                                valor = False
                                activar1 = 1
                                break
                        if activar1 == 1:
                            break

                    else:
                        activar = 1

                if activar == 1:
                    i['establecer'] = str(cambiarmínimo)
                    break
        # ingresar dinero a caja
        if elegir1 == 3:
            limpiar(os)
            marco_blanco_fondo(Cursor, Fore, x, y)
            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
            while valor:
                for i in ingreso['cajero']:
                    print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Dinero en caja: " + i['dinero'].center(16))
                    print(Cursor.POS(x + 20, y + 8) + Back.MAGENTA + Fore.WHITE + "Dinero asegurado: " + i['ganado'].center(16))
                print(Cursor.POS(x + 3, y + 12) + Back.MAGENTA + Fore.WHITE + "Seleccione como ingresar dinero a caja")
                print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "1: UTILIZAR DINERO ASEGURADO")
                print(Cursor.POS(x + 3, y + 16) + Back.MAGENTA + Fore.WHITE + "2: INGRESO NUEVO DE DINERO")
                print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                while True:
                    if activar == 1:
                        break
                    tecla = getch()
                    if tecla == b'1':
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                        for i in ingreso['cajero']:
                            asegurado = int(i['ganado'])
                            cajita = int(i['dinero'])
                            print(Cursor.POS(x + 20, y + 6) + Back.MAGENTA + Fore.WHITE + "Dinero asegurado: " + i['ganado'].center(16))
                        print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Ingrese la cantidad para la caja:")
                        print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                        ingresar = int(input(Cursor.POS(x + 42, y + 14)))
                        if ingresar > asegurado:
                            limpiar(os)
                            marco_blanco_fondo(Cursor, Fore, x, y)
                            marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                            print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Sin dinero asegurado suficiente")
                            print(Cursor.POS(x + 3, y + 18) + Back.MAGENTA + Fore.WHITE + letreros[6])
                            print(Cursor.POS(x + 3, y + 20) + Back.MAGENTA + Fore.WHITE + letreros[5])
                            while True:
                                tecla = getch()
                                if tecla == b'\r':
                                    limpiar(os)
                                    marco_blanco_fondo(Cursor, Fore, x, y)
                                    marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                                    activar1 = 1
                                    break
                                elif tecla == b'\x1b':
                                    valor = False
                                    activar1 = 1
                                    break
                            if activar1 == 1:
                                break
                        else:
                            resta = asegurado - ingresar
                            suma = ingresar + cajita
                            i['ganado'] = str(resta)
                            i['dinero'] = str(suma)
                            activar = 1
                            valor = False
                            break

                    elif tecla == b'2':
                        limpiar(os)
                        marco_blanco_fondo(Cursor, Fore, x, y)
                        marco_morado_fondo(Cursor, Fore, x - 4, y + 1)
                        for i in ingreso['cajero']:
                            cajita = int(i['dinero'])
                        print(Cursor.POS(x + 3, y + 14) + Back.MAGENTA + Fore.WHITE + "Ingrese la cantidad para la caja:")
                        print(Cursor.POS(x + 41, y + 14) + Fore.BLACK + str('█' * 24))
                        ingresar = int(input(Cursor.POS(x + 42, y + 14)))
                        suma = ingresar + cajita
                        i['dinero'] = str(suma)
                        activar = 1
                        valor = False
                        break

                    elif tecla == b'\x1b':
                        valor = False
                        break
    except:
        caja_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir1, getch, os)

    if activar == 1:
        with open("d03-p10-equipo-04.json", 'w') as file:
            json.dump(ingreso, file, indent=4)

    limpiar(os)
    pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
    if elegir1 == 0:
        print(Cursor.POS(x + 19, y + 14) + Back.BLUE + Fore.WHITE + "Hacer corte de caja".center(23) + letreros[16])
    if elegir1 == 1:
        print(Cursor.POS(x + 19, y + 16) + Back.BLUE + Fore.WHITE + "Límitar corte de caja".center(23) + letreros[16])
    if elegir1 == 2:
        print(Cursor.POS(x + 19, y + 18) + Back.BLUE + Fore.WHITE + "Dinero mínimo en caja".center(23) + letreros[16])
    if elegir1 == 3:
        print(Cursor.POS(x + 18, y + 20) + Back.BLUE + Fore.WHITE + "Ingresar dinero en caja".center(23) + letreros[16])

# contraseña
def procesador(Cursor, Fore, x, y, Back, letreros, os, json, sesión, getch, sí, verdad):

    cancelar = 0

    print(Cursor.POS(x, 20) + Fore.BLACK + Back.WHITE + letreros[5])
    print(Cursor.POS(x, 21) + Fore.BLACK + Back.WHITE + letreros[17])
    while True:
        tecla = getch()
        if tecla == b'\r':
            limpiar(os)
            pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
            usuario = str.lower(input(Cursor.POS(x+27, 16)))
            break
        elif tecla == b'\x1b':
            cancelar += 1
            break

    with open('d03-p10-equipo-04.json') as file:
        ingreso = json.load(file)

    admin = ''
    comparar = []

    valor = True
    if cancelar == 0:
        while valor:
            if usuario == 'admin':
                admin = '000000'

            activador = 0

            if admin == '000000':
                for i in ingreso['perfiles']:
                    if admin == i['ID']:
                        valor = False
                        activador = 1
                        comparar = i['contrasena']
                        sesión.append(i['ID'])

            else:
                for i in ingreso['perfiles']:
                    if usuario == i['ID']:
                        valor = False
                        activador = 1
                        comparar = i['contrasena']

                        sesión.append(i['ID'])

            if activador == 0:
                limpiar(os)
                pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
                print(Cursor.POS(x, 20) + Fore.BLACK + Back.WHITE + letreros[4])
                print(Cursor.POS(x, 21) + Fore.BLACK + Back.WHITE + letreros[5])
                print(Cursor.POS(x, 22) + Fore.BLACK + Back.WHITE + letreros[6])
                while True:
                    tecla = getch()
                    if tecla == b'\r':
                        break
                    elif tecla == b'\x1b':
                        cancelar += 1
                        break

                if cancelar == 1:
                    break

                limpiar(os)
                pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
                usuario = str(input(Cursor.POS(x+27, 16)))

            if cancelar == 1:
                break

    if cancelar == 1:
        return 0

    limpiar(os)
    pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
    print(Cursor.POS(x+27, 16) + usuario)
    contraseña = str(input(Cursor.POS(x+27, 18)))

    valor = True
    while valor:
        activador = 0
        for i in ingreso['perfiles']:
            if contraseña == comparar:
                valor = False
                activador = 1
                verdad.append(sí)

        if activador == 0:
            limpiar(os)
            pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
            print(Cursor.POS(x, 20) + Fore.BLACK + Back.WHITE + letreros[4])
            print(Cursor.POS(x, 21) + Fore.BLACK + Back.WHITE + letreros[7])
            print(Cursor.POS(x, 22) + Fore.BLACK + Back.WHITE + letreros[6])
            print(Cursor.POS(x+27, 16) + usuario)
            while True:
                tecla = getch()
                if tecla == b'\r':
                    break
                elif tecla == b'\x1b':
                    cancelar += 1
                    break

            if cancelar == 1:
                break

            limpiar(os)
            pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
            print(Cursor.POS(x+27, 16) + usuario)
            contraseña = str(input(Cursor.POS(x+27, 18)))

        if cancelar == 1:
            break

    if cancelar == 1:
        sesión.clear()
        limpiar(os)
        pantalla_ingreso(Cursor, Fore, x, y, Back, letreros)
        procesador(Cursor, Fore, x, y, Back, letreros, os, json, sesión, getch, sí, verdad)

# solo venta
def venta(Cursor, Fore, x, y, Back, letreros, os, getch, json, sesión):
    contador = 2
    contador5 = 0
    intentos = [0]
    valor2 = True
    while valor2:
        pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
        print(Cursor.POS(x + 42, y + 8) + Back.BLUE + Fore.WHITE + "Agregar al carrito".center(16) + letreros[16])
        for i in intentos:
            if contador5 < 0:
                contador5 = 0
            elif contador5 > 4:
                contador5 = 4
            entrada = getch()
            if entrada == b'H':
                contador5 -= 1
                intentos.append(i)
            elif entrada == b'P':
                contador5 += 1
                intentos.append(i)
            if contador5 == 0:
                limpiar(os)
                pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
                print(Cursor.POS(x + 42, y + 8) + Back.BLUE + Fore.WHITE + "Agregar al carrito".center(16) + letreros[16])
                intentos.append(i)
            if contador5 == 1:
                limpiar(os)
                pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
                print(Cursor.POS(x + 42, y + 10) + Back.BLUE + Fore.WHITE + "Efectuar venta".center(16) + letreros[16])
                intentos.append(i)
            if contador5 == 2:
                limpiar(os)
                pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
                print(Cursor.POS(x + 42, y + 14) + Back.BLUE + Fore.WHITE + "Quitar del carrito".center(16) + letreros[16])
                intentos.append(i)
            if contador5 == 3:
                limpiar(os)
                pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
                print(Cursor.POS(x + 42, y + 16) + Back.BLUE + Fore.WHITE + "Cancelar venta".center(16) + letreros[16])
                intentos.append(i)
            if contador5 == 4:
                limpiar(os)
                pantalla_vender(Cursor, Fore, x, y, Back, letreros, sesión, json)
                print(Cursor.POS(x + 42, y + 20) + Back.BLUE + Fore.WHITE + letreros[14].center(16) + letreros[16])
                intentos.append(i)
            if entrada == b'\r':
                if contador5 == 4:
                    valor2 = False
                    if '000000' in sesión:
                        limpiar(os)
                        pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                        print(Cursor.POS(x + 29, y + 10) + Back.BLUE + Fore.WHITE + letreros[12].center(9) + letreros[16])
                    break
                else:
                    vender_empresa(Cursor, Fore, x, y, Back, letreros, json, contador5, os, getch, sesión)

# programa
def administración(Cursor, Fore, x, y, Back, letreros, os, getch, json, sesión):
    intentos = [0]
    limpiar(os)
    contador = 0

    valor = True

    while valor:
        pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
        print(Cursor.POS(x + 29, y + 6) + Back.BLUE + Fore.WHITE + letreros[10].center(9) + letreros[16])
        for i in intentos:
            if contador < 0:
                contador = 0
            elif contador > 4:
                contador = 4
            entrada = getch()
            if entrada == b'H':
                contador -= 1
                intentos.append(i)
            elif entrada == b'P':
                contador += 1
                intentos.append(i)
            if contador == 0:
                limpiar(os)
                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                print(Cursor.POS(x + 29, y + 6) + Back.BLUE + Fore.WHITE + letreros[10].center(9) + letreros[16])
                intentos.append(i)

            if contador == 1:
                limpiar(os)
                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                print(Cursor.POS(x + 29, y + 8) + Back.BLUE + Fore.WHITE + letreros[11].center(9) + letreros[16])
                intentos.append(i)

            if contador == 2:
                limpiar(os)
                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                print(Cursor.POS(x + 29, y + 10) + Back.BLUE + Fore.WHITE + letreros[12].center(9) + letreros[16])
                intentos.append(i)

            if contador == 3:
                limpiar(os)
                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                print(Cursor.POS(x + 29, y + 12) + Back.BLUE + Fore.WHITE + letreros[13].center(9) + letreros[16])
                intentos.append(i)

            if contador == 4:
                limpiar(os)
                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                print(Cursor.POS(x + 29, y + 14) + Back.BLUE + Fore.WHITE + letreros[14].center(9) + letreros[16])
                intentos.append(i)

            if entrada == b'\r':
                if contador == 0:
                    elegir2 = 0
                    limpiar(os)
                    pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                    print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Dar de Alta".center(19) + letreros[16])
                    for i in intentos:
                        if elegir2 == 10:
                            break
                        if elegir2 < 0:
                            elegir2 = 0
                        elif elegir2 > 5:
                            elegir2 = 5
                        entrada = getch()
                        if entrada == b'H':
                            elegir2 -= 1
                            intentos.append(i)
                        elif entrada == b'P':
                            elegir2 += 1
                            intentos.append(i)
                        if elegir2 == 0:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Dar de Alta".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir2 == 1:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 8) + Back.WHITE + Fore.BLACK + "Dar de Baja".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir2 == 2:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 10) + Back.WHITE + Fore.BLACK + "Buscar Empleado".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir2 == 3:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 12) + Back.WHITE + Fore.BLACK + "Listar Empleados".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir2 == 4:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 14) + Back.WHITE + Fore.BLACK + "Cambiar contraseñas".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir2 == 5:
                            limpiar(os)
                            pantalla_empleados(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 16) + Back.WHITE + Fore.BLACK + "Salir".center(19) + letreros[16])
                            intentos.append(i)
                        if entrada == b'\r':
                            if elegir2 == 5:
                                limpiar(os)
                                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                                print(Cursor.POS(x + 29, y + 6) + Back.BLUE + Fore.WHITE + letreros[10].center(9) + letreros[16])
                                elegir2 = 10

                            else:
                                empleados_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir2, os, getch)


                if contador == 1:
                    elegir3 = 0
                    limpiar(os)
                    pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                    print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Agregar".center(19) + letreros[16])
                    for i in intentos:
                        if elegir3 == 10:
                            break
                        if elegir3 < 0:
                            elegir3 = 0
                        elif elegir3 > 5:
                            elegir3 = 5
                        entrada = getch()
                        if entrada == b'H':
                            elegir3 -= 1
                            intentos.append(i)
                        elif entrada == b'P':
                            elegir3 += 1
                            intentos.append(i)
                        if elegir3 == 0:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 6) + Back.WHITE + Fore.BLACK + "Agregar".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir3 == 1:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 8) + Back.WHITE + Fore.BLACK + "Eliminar".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir3 == 2:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 10) + Back.WHITE + Fore.BLACK + "Buscar Producto".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir3 == 3:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 12) + Back.WHITE + Fore.BLACK + "Listar Productos".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir3 == 4:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 14) + Back.WHITE + Fore.BLACK + "Devoluciones".center(19) + letreros[16])
                            intentos.append(i)
                        if elegir3 == 5:
                            limpiar(os)
                            pantalla_productos(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 24, y + 16) + Back.WHITE + Fore.BLACK + "Salir".center(19) + letreros[16])
                            intentos.append(i)
                        if entrada == b'\r':
                            if elegir3 == 5:
                                limpiar(os)
                                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                                print(Cursor.POS(x + 29, y + 8) + Back.BLUE + Fore.WHITE + letreros[11].center(9) +letreros[16])
                                elegir3 = 10

                            else:
                                productos_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir3, os, getch)
                if contador == 2:
                    limpiar(os)
                    venta(Cursor, Fore, x, y, Back, letreros, os, getch, json, sesión)

                if contador == 3:
                    elegir = 0
                    limpiar(os)
                    pantalla_empresa(Cursor, Fore, x, y, Back, letreros)
                    print(Cursor.POS(x + 26, y + 6) + Back.BLUE + Fore.WHITE + letreros[18].center(16) + letreros[16])
                    for i in intentos:
                        if elegir == 10:
                            break
                        if elegir < 0:
                            elegir = 0
                        elif elegir > 2:
                            elegir = 2
                        entrada = getch()
                        if entrada == b'H':
                            elegir -= 1
                            intentos.append(i)
                        elif entrada == b'P':
                            elegir += 1
                            intentos.append(i)
                        if elegir == 0:
                            limpiar(os)
                            pantalla_empresa(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 26, y + 6) + Back.BLUE + Fore.WHITE + letreros[18].center(16) + letreros[16])
                            intentos.append(i)
                        if elegir == 1:
                            limpiar(os)
                            pantalla_empresa(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 26, y + 8) + Back.BLUE + Fore.WHITE + letreros[19].center(16) + letreros[16])
                            intentos.append(i)
                        if elegir == 2:
                            limpiar(os)
                            pantalla_empresa(Cursor, Fore, x, y, Back, letreros)
                            print(Cursor.POS(x + 26, y + 10) + Back.BLUE + Fore.WHITE + letreros[14].center(16) + letreros[16])
                            intentos.append(i)
                        if entrada == b'\r':
                            if elegir == 0:
                                elegir1 = 0
                                limpiar(os)
                                pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
                                print(Cursor.POS(x + 26, y + 14) + Back.BLUE + Fore.WHITE + letreros[20].center(16) + letreros[16])
                                for i in intentos:
                                    if elegir1 < 0:
                                        elegir1 = 0
                                    elif elegir1 > 3:
                                        elegir1 = 3
                                    entrada = getch()
                                    if entrada == b'H':
                                        elegir1 -= 1
                                        intentos.append(i)
                                    elif entrada == b'P':
                                        elegir1 += 1
                                        intentos.append(i)
                                    if elegir1 == 0:
                                        limpiar(os)
                                        pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 26, y + 14) + Back.BLUE + Fore.WHITE + letreros[20].center(16) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 1:
                                        limpiar(os)
                                        pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 26, y + 16) + Back.BLUE + Fore.WHITE + letreros[21].center(16) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 2:
                                        limpiar(os)
                                        pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 26, y + 18) + Back.BLUE + Fore.WHITE + letreros[22].center(16) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 3:
                                        limpiar(os)
                                        pantalla_empresa_edición(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 26, y + 20) + Back.BLUE + Fore.WHITE + letreros[14].center(16) + letreros[16])
                                        intentos.append(i)
                                    if entrada == b'\r':
                                        if elegir1 == 3:
                                            limpiar(os)
                                            pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                                            print(Cursor.POS(x + 29, y + 12) + Back.BLUE + Fore.WHITE + letreros[13].center(9) + letreros[16])
                                            elegir = 10
                                            break
                                        else:
                                            edicion_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir1, getch, os)

                            if elegir == 1:
                                elegir1 = 0
                                limpiar(os)
                                pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                print(Cursor.POS(x + 19, y + 14) + Back.BLUE + Fore.WHITE + "Hacer corte de caja".center(23) + letreros[16])
                                for i in intentos:
                                    if elegir1 < 0:
                                        elegir1 = 0
                                    elif elegir1 > 4:
                                        elegir1 = 4
                                    entrada = getch()
                                    if entrada == b'H':
                                        elegir1 -= 1
                                        intentos.append(i)
                                    elif entrada == b'P':
                                        elegir1 += 1
                                        intentos.append(i)
                                    if elegir1 == 0:
                                        limpiar(os)
                                        pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 19, y + 14) + Back.BLUE + Fore.WHITE + "Hacer corte de caja".center(23) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 1:
                                        limpiar(os)
                                        pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 19, y + 16) + Back.BLUE + Fore.WHITE + "Límitar corte de caja".center(23) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 2:
                                        limpiar(os)
                                        pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 19, y + 18) + Back.BLUE + Fore.WHITE + "Dinero mínimo en caja".center(23) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 3:
                                        limpiar(os)
                                        pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 18, y + 20) + Back.BLUE + Fore.WHITE + "Ingresar dinero en caja".center(23) + letreros[16])
                                        intentos.append(i)
                                    if elegir1 == 4:
                                        limpiar(os)
                                        pantalla_empresa_dinero(Cursor, Fore, x, y, Back, letreros, json)
                                        print(Cursor.POS(x + 26, y + 24) + Back.BLUE + Fore.WHITE + letreros[14].center(16) + letreros[16])
                                        intentos.append(i)
                                    if entrada == b'\r':
                                        if elegir1 == 4:
                                            limpiar(os)
                                            pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                                            print(Cursor.POS(x + 29, y + 12) + Back.BLUE + Fore.WHITE + letreros[13].center(9) + letreros[16])
                                            elegir = 10
                                            break
                                        else:
                                            caja_empresa(Cursor, Fore, x, y, Back, letreros, json, elegir1, getch, os)

                            if elegir == 2:
                                limpiar(os)
                                pantalla_admin(Cursor, Fore, x, y, Back, letreros, contador)
                                print(Cursor.POS(x + 29, y + 12) + Back.BLUE + Fore.WHITE + letreros[13].center(9) + letreros[16])
                                break

                if contador == 4:
                    valor = False
                    break

# limpiar consola
def limpiar(os):
    os.system("cls")

# marcos
def marco_blanco(Cursor, Fore, x, y):
    # 71 rectángulos

    for i in range(1, 30):

        print(Cursor.POS(x-1, y-1) + Fore.WHITE + str("█"*71))
        y = y + 1

def marco_blanco_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.WHITE + str("█"*71))
        y = y + 1

def marco_verde_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.GREEN + str("█"*71))
        y = y + 1

def marco_rojo_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.RED + str("█"*71))
        y = y + 1

def marco_morado_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.MAGENTA + str("█"*71))
        y = y + 1

def marco_cyan_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.CYAN + str("█"*71))
        y = y + 1

def marco_amarillo_fondo(Cursor, Fore, x, y):
    # 71 rectángulos
    y -= 2
    x += 3

    for i in range(1, 30):
        print(Cursor.POS(x, y) + Fore.YELLOW + str("█"*71))
        y = y + 1

# función para imprimir y colorama
def imprimir():
    from colorama import init
    init(autoreset=True)
    programa()

# imprimir
imprimir()

# aquí termina la práctica