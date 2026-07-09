tareas = []

#Funciones de menú
def imprimir_menu():
    print(f"{'='*8}MENÚ PRINCIPAL{'='*8}")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("" + "="*30)

def obtener_opcion() -> int:
    while True:
        opcion = input("Ingrese su opción: ")
        if opcion.isdigit() and 1 <= int(opcion) <= 6:
            return int(opcion)
        else:
            print("Opción no válida. Por favor, ingrese un número del 1 al 6.")

#Funciones principales
def agregar_tarea(tareas: list) -> None:
    descripcion = input("Ingrese la descripción de la tarea: ")
    if not validar_descripcion(descripcion):
        print("Descripción inválida. Debe contener al menos un carácter.")
        return
    prioridad = input("Ingrese la prioridad de la tarea (1-10): ")
    if not validar_prioridad(prioridad):
        print("Prioridad inválida. Debe ser un número entre 1 y 10.")
        return
    tiempo_estimado = input("Ingrese el tiempo estimado para completar la tarea: ")
    if not validar_tiempo_estimado(tiempo_estimado):
        print("Tiempo estimado inválido. Debe ser un número decimal mayor que 0.")
        return

    for tarea in tareas:
        if tarea["descripcion"] == descripcion:
            print("La tarea ya existe.")
            return

    tareas.append({"descripcion": descripcion, "prioridad": prioridad, "tiempo_estimado": tiempo_estimado, "completada": False})
    print(f"Tarea {descripcion} agregada exitosamente.")

def buscar_tarea(tareas: list, descripcion: str) -> int:
    for i, tarea in enumerate(tareas):
        if tarea["descripcion"] == descripcion:
            return i
    return -1

def eliminar_tarea(tareas: list) -> None:
    descripcion = input("Ingrese la descripción de la tarea a eliminar: ")
    index = buscar_tarea(tareas, descripcion)
    if index != -1:
        tareas.pop(index)
        print(f"La tarea {descripcion} se ha eliminado exitosamente.")
    else:
        print(f"La tarea {descripcion} no se encuentra registrada.")

def actualizar_estado(tareas: list) -> None:
    for tarea in tareas:
        if int(tarea["prioridad"]) >= 5:
            tarea["completada"] = True
    print("Estados actualizados.")

def mostrar_tareas(tareas: list) -> None:
    actualizar_estado(tareas)
    if tareas:
        print("\n=== LISTA DE TAREAS ===\n")
        for tarea in tareas:
            estado = "Completada" if tarea["completada"] else "Pendiente"
            print(f"Descripción: {tarea['descripcion']}")
            print(f"Prioridad: {tarea['prioridad']}")
            print(f"Tiempo estimado: {tarea['tiempo_estimado']}")
            print(f"Estado: {estado}")
            print("********************************************")
    else:
        print("No hay tareas registradas.")

#Validaciones
def validar_descripcion(descripcion: str) -> bool:
    return len(descripcion) > 0 and descripcion.replace(" ", "").isalpha()

def validar_prioridad(prioridad: str) -> bool:
    try:
        prioridad = int(prioridad)
        return 1 <= prioridad <= 10
    except (ValueError, TypeError):
        return False
    
def validar_tiempo_estimado(tiempo_estimado: str) -> bool:
    try:
        tiempo_estimado = float(tiempo_estimado)
        return tiempo_estimado > 0
    except (ValueError, TypeError):
        return False
    
#Inicio del programa
def main():
    while True:
        imprimir_menu()
        opcion = obtener_opcion()

        if opcion == 1:
            agregar_tarea(tareas)
        elif opcion == 2:
            descripcion = input("Ingrese la descripción de la tarea a buscar: ")
            index = buscar_tarea(tareas, descripcion)
            if index != -1:
                print(f"Tarea encontrada: {tareas[index]['descripcion']}")
            else:
                print("Tarea no encontrada.")
        elif opcion == 3:
            eliminar_tarea(tareas)
        elif opcion == 4:
            actualizar_estado(tareas)
        elif opcion == 5:
            mostrar_tareas(tareas)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break
        else:
            print("Opción no válida. Por favor, ingrese un número del 1 al 6.")

if __name__ == "__main__":
    main()
