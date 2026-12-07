# Taller Momento 1 - registro de estudiantes y notas

# diccionario donde la llave es el nombre del estudiante y el valor es su lista de notas
estudiantes = {}

NOTA_MINIMA = 3.0


def mostrar_menu():
    print("\n===== MENU =====")
    print("1. Registrar Ingreso")
    print("2. Registrar Nota")
    print("3. Ver Promedio")
    print("4. Salir")


def registrar_ingreso():
    nombre = input("Nombre del estudiante: ").strip().title()
    if nombre == "":
        print("El nombre no puede estar vacio")
        return
    if nombre in estudiantes:
        print(nombre, "ya esta registrado")
    else:
        estudiantes[nombre] = []
        print("Se registro a", nombre)


def registrar_nota():
    nombre = input("Nombre del estudiante: ").strip().title()
    if nombre not in estudiantes:
        print("Ese estudiante no existe, primero registre el ingreso")
        return
    try:
        nota = float(input("Nota (0 a 5): "))
    except ValueError:
        print("Tiene que ser un numero")
        return
    if nota < 0 or nota > 5:
        print("La nota tiene que estar entre 0 y 5")
        return
    estudiantes[nombre].append(nota)
    print("Nota guardada")


def calcular_promedio(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def aprueba(promedio):
    return promedio >= NOTA_MINIMA


def ver_promedio():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    for nombre, notas in estudiantes.items():
        if len(notas) == 0:
            print(nombre, "- no tiene notas todavia")
            continue
        promedio = calcular_promedio(notas)
        if aprueba(promedio):
            estado = "Aprueba"
        else:
            estado = "Reprueba"
        print(f"{nombre} - notas: {notas} - promedio: {promedio:.2f} - {estado}")


def main():
    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Elija una opcion: ").strip()
        if opcion == "1":
            registrar_ingreso()
        elif opcion == "2":
            registrar_nota()
        elif opcion == "3":
            ver_promedio()
        elif opcion == "4":
            print("Saliendo del programa...")
        else:
            print("Opcion no valida")


if __name__ == "__main__":
    main()
