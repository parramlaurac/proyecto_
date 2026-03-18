# Actividad: Sistema Gestión Básica de Estudiantes
# Descripción: Este programa permite registrar estudiantes, calcular su promedio y determinar su estado académico.
# Autores: Norman Raúl Aya, Laura Camila Parra 


print("===========================================")
print("          REGISTRO DE ESTUDIANTES ")


estudiantes = []

def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
   
    
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad < 0 or edad > 100:
                print("Edad inválida, ingrese solo números entre 1 y 100")
            else:
                break
        except ValueError:
            print("Edad inválida, ingrese solo números entre 1 y 100")

    while True:    
        try:
            n1 = float(input("Ingrese nota 1: "))
            if n1 < 0 or n1 > 5:
                print("Nota inválida, ingrese solo números entre 0 y 5")
            else:
                break
        except ValueError:
            print("Nota inválida, ingrese solo números entre 0 y 5")

    while True:    
        try:
            n2 = float(input("Ingrese nota 2: "))
            if n2 < 0 or n2 > 5:
                print("Nota inválida, ingrese solo números entre 0 y 5")
            else:
                break
        except ValueError:
            print("Nota inválida, ingrese solo números entre 0 y 5")

    while True:    
        try:
            n3 = float(input("Ingrese nota 3: "))
            if n3 < 0 or n3 > 5:
                print("Nota inválida, ingrese solo números entre 0 y 5")
            else:
                break
        except ValueError:
            print("Nota inválida, ingrese solo números entre 0 y 5")

    return nombre, edad, n1, n2, n3


def calcular_promedio(n1, n2, n3):
    return round((n1 + n2 + n3) / 3, 2)


def evaluar_estado(prom):
    if prom >= 4:
        return "Aprobado"
    elif prom >= 3:
        return "En recuperación"
    else:
        return "Reprobado"


total = 0
suma = 0

while True:
    print("\n1. Registrar estudiante")
    print("2. Salir")

    op = input("Opción: ")

    if op == "1":
        nombre, edad, n1, n2, n3 = registrar_estudiante()

        promedio = calcular_promedio(n1, n2, n3)
        estado = evaluar_estado(promedio)

        print(f"Promedio: {promedio:.2f}")
        print("Estado:", estado)

       
        estudiantes.append({
            "nombre": nombre,
            "edad": edad,
            "promedio": promedio,
            "estado": estado
        })

        total += 1
        suma += promedio
    
    elif op == "2":
        break

    else:
        print("Opción inválida, digite un número entre 1 y 2")

print("\nTotal de estudiantes:", total)


if total > 0:
    print("")
    print("Estudiantes registrados:")
    
for p in estudiantes:
    print(f"Nombre: {p['nombre']}, Edad: {p['edad']}, Promedio: {p['promedio']}, Estado: {p['estado']} ")


if total == 0:
    print("")
    print("El proceso ha finalizado, ¡Buen día!")
    print("")


if suma > 0:
    print("")
    print(f"Promedio general: {(suma / total):.2f}")
    print("")
    print("El proceso ha finalizado, ¡Buen día!")
    print("")