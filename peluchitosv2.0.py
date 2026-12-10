""" Sistema de inventario de la tienda peluchitos (CRUD Create, Read, Update, Delete). El programa
debe tener las opciones de Agregar, Buscar, Ver Inventario, Modificar, Eliminar y Salir, los datos
 a almacenar por cada peluche son: id, nombre, existencias, precio, fecha de ingreso
 Agregar un item de venta en el que se solicita el nombre del peluche y la cantidad a vender, se valida
 que si exista y que si este la cantidad a comprar, si existe y esta la cantidad, se calcula y muestra el valor a pagar, adicional
 se debe actualizar la existencia del inventario."""

"""from datetime import date

lista_id = []
lista_nombre = []
lista_precio = []
lista_existencia = []
lista_fecha_ingreso = []

opcion = 0
cont_id = 0
while opcion != 7:
    print("\n********************** Peluchitos.com *******************\n")
    opcion = int(input("1. Agregar \n2. Buscar \n3. Ver Inventario \n4. Modificar \n5. Eliminar \n6. Realizar venta \n7.Salir \nDigite una opción:  "))
    match opcion:
        case 1:
            cont_id = cont_id + 1
            lista_id.append(cont_id)
            lista_nombre.append(input("\nIngrese nombre: "))
            lista_precio.append(float(input("Ingrese precio: ")))
            lista_existencia.append(int(input("Ingrese cantidad: ")))
            lista_fecha_ingreso.append(date.today())
        case 2:
            nombre = input("\nDigite el nombre del peluche a buscar: ")
            existe = False
            for indice, item in enumerate(lista_nombre):
                if nombre == item:
                    print("\nPeluche encontrado: ")
                    print("\nId: ", lista_id[indice])
                    print("Nombre: ", lista_nombre[indice])
                    print("Precio: ", lista_precio[indice])
                    print("Existencia: ", lista_existencia[indice])
                    print("Fecha ingreso: ", lista_fecha_ingreso[indice])
                    existe = True
            if not existe:
                print("\n!Peluche no encontrado¡")
        case 3:
            print("\n******** Inventario ********")
            for i in range(len(lista_id)):
                print("\nId: ",lista_id[i])
                print("Nombre: ", lista_nombre[i])
                print("Precio: ", lista_precio[i])
                print("Existencia: ", lista_existencia[i])
                print("Fecha ingreso: ", lista_fecha_ingreso[i])
        case 4:
            nombre = input("\nDigite el nombre del peluche a buscar: ")
            existe = False
            for indice, item in enumerate(lista_nombre):
                if nombre == item:
                    print("\nPeluche encontrado: ")
                    lista_nombre[indice] = input("Digite el nuevo nombre: ")
                    lista_precio[indice] = float(input("Digite el precio: "))
                    lista_existencia[indice] = int(input("Digite el existencia: "))
                    existe = True
            if not existe:
                print("\n¡Peluche no encontrado!")
        case 5:
            nombre = input("\nDigite el nombre del peluche a eliminar: ")
            existe = False
            for indice, item in enumerate(lista_nombre):
                if nombre == item:
                    print("\nPeluche encontrado: ")
                    del lista_id[indice]
                    del lista_nombre[indice]
                    del lista_precio[indice]
                    del lista_existencia[indice]
                    del lista_fecha_ingreso[indice]
                    existe = True
            if not existe:
                print("\n¡Peluche no encontrado!")
        case 6:
            nombre = input("Digite el nombre del peluche: ")
            cantidad = int(input("Digite la cantidad de peluches: "))
            existe = False
            for indice, item in enumerate(lista_nombre):
                if nombre == item:
                    print("\nPeluche encontrado: ")
                    if lista_existencia[indice] >= cantidad:
                        print(f"Los {cantidad} peluches de {nombre} cuestan: ${cantidad * lista_precio[indice]}")
                        lista_existencia[indice] -= cantidad
                        print("La nueva existencia es: ", lista_existencia[indice])
                    else:
                        print("No es posible realizar la venta, no se cuenta con el inventario")
                    existe = True
            if not existe:
                print("\n!Peluche no encontrado¡")
        case _:
            print("ERROR: Opcion invalida")
"""



""" Teoría - Listas:
1. Mantienen el orden de los elementos
2. Se pueden modificar después de crearlas (mutabilidad)
3. Permiten almacenar datos repetidos
4. Pueden contener diferentes tipos de datos

frutas = ["manzana", "pera", "uva", "mango"]

# Operaciones basicas

# Acceder.... 1 posicion es la 0 y la ultima tamaño - 1
print(frutas[0])
print(frutas[3])

# Agregar
frutas.append("kiwi")
print(frutas[4])
print(frutas)

#Eliminar
frutas.remove("mango")
print(frutas)

#Modificar
frutas[2]="banano"
print(frutas)

#Como determina la cantidad de elementos de una lista
print(len(frutas))
"""

"""Diccionarios
Son estructuras que almacenan informacion mediante pares de clave y valor (key: value)

1. Almacena datos mediante claves y valores
2. Se pueden modificar
3. Las claves deben ser únicas.
3. Permiten acceder a los datos mediante su clave en lugar de una posición

Operaciones basicas con diccionarios

peluchito = {
    "id": 1,
    "nombre": "Ironman",
    "precio": "12000",
    "existencia": 100,
    "fecha de ingreso": "03/12/2026"
}

#Consultar
print(peluchito["nombre"])

#Agregar un par llave,valor
peluchito["tamano"]="Grande"
print(peluchito)

#Modificar
peluchito["nombre"] = "Hulk"
print(peluchito)

#Eliminar un par llave,valor
peluchito.pop("tamano")
print(peluchito)

#Obtener claves
print(peluchito.keys())

#Obtener valores
print(peluchito.values())"""

from datetime import date

def imprimir_menu():
    print("\n********************** Peluchitos.com *******************\n")
    opcion = int(input("1. Agregar \n2. Buscar \n3. Ver Inventario \n4. Modificar \n5. Eliminar \n6. Realizar venta \n7. Salir \nDigite una opción:  "))
    return opcion

def crear_peluche(id):
    nombre = input("\nIngrese nombre: ")
    precio = float(input("Ingrese precio: "))
    existencia = int(input("Ingrese cantidad: "))
    fecha_ingreso = date.today()
    lista_peluchitos.append({
        "id": cont_id,
        "nombre": nombre,
        "precio": precio,
        "existencia": existencia,
        "fecha_de_ingreso": fecha_ingreso
    })

lista_peluchitos = []

opcion = 0
cont_id = 0


def buscar_peluche(nombre):
    global existe, item
    existe = False
    for item in lista_peluchitos:
        if nombre == item["nombre"]:
            print("\nPeluche encontrado: ")
            print("\nId: ", item["id"])
            print("Nombre: ", item["nombre"])
            print("Precio: ", item["precio"])
            print("Existencia: ", item["existencia"])
            print("Fecha ingreso: ", item["fecha_de_ingreso"])
            existe = True
    if not existe:
        print("\n!Peluche no encontrado¡")


def mostar_inventario():
    global item
    print("\n******** Inventario ********")
    for item in lista_peluchitos:
        print(id(item))
        print("\nId: ", item["id"])
        print("Nombre: ", item["nombre"])
        print("Precio: ", item["precio"])
        print("Existencia: ", item["existencia"])
        print("Fecha ingreso: ", item["fecha_de_ingreso"])


def modificar_peluche():
    global nombre, existe, item
    nombre = input("\nDigite el nombre del peluche a buscar: ")
    existe = False
    for item in lista_peluchitos:
        if nombre == item["nombre"]:
            print("\nPeluche encontrado: ")
            item["nombre"] = input("Digite el nuevo nombre: ")
            item["precio"] = float(input("Digite el precio: "))
            item["existencia"] = int(input("Digite la existencia: "))
            existe = True
    if not existe:
        print("\n¡Peluche no encontrado!")


def eliminar_peluche():
    global nombre, existe, item
    nombre = input("\nDigite el nombre del peluche a eliminar: ")
    existe = False
    for indice, item in enumerate(lista_peluchitos):
        if nombre == item["nombre"]:
            print("\nPeluche encontrado: ")
            del lista_peluchitos[indice]
            existe = True
    if not existe:
        print("\n¡Peluche no encontrado!")


def realizar_venta():
    global nombre, existe, item
    nombre = input("Digite el nombre del peluche: ")
    cantidad = int(input("Digite la cantidad de peluches: "))
    existe = False
    for item in lista_peluchitos:
        if nombre == item["nombre"]:
            print("\nPeluche encontrado: ")
            if item["existencia"] >= cantidad:
                print(f"Los {cantidad} peluches de {nombre} cuestan: ${cantidad * item['precio']}")
                item["existencia"] -= cantidad
                if cantidad <= 20:
                    print(f"ALERTA: El producto {item['nombre']} se está agotando")
                print("La nueva existencia es: ", item["existencia"])
            else:
                print("No es posible realizar la venta, no se cuenta con el inventario")
            existe = True
    if not existe:
        print("\n!Peluche no encontrado¡")


while opcion != 7:
    opcion = imprimir_menu()
    match opcion:
        case 1:
            cont_id = cont_id + 1
            crear_peluche(cont_id)
        case 2:
            nombre = input("\nDigite el nombre del peluche a buscar: ")
            buscar_peluche(nombre)
        case 3:
            mostar_inventario()
        case 4:
            modificar_peluche()
        case 5:
            eliminar_peluche()
        case 6:
            realizar_venta()
        case _:
            print("ERROR: Opcion invalida")