# Dashboard.py
# Autor: Jostyn Gomez
# Materia: Programación Orientada a Objetos
# Descripción: Dashboard personalizado para la gestión de tareas y proyectos académicos

import os
import subprocess

# ------------------------------
# Clase Dashboard (Adaptación POO)
# ------------------------------
class Dashboard:

    def __init__(self):
        self.ruta_base = os.path.dirname(__file__)
        self.unidades = {
            '1': 'Unidad 1',
            '2': 'Unidad 2'
        }

    def mostrar_codigo(self, ruta_script):
        ruta_script_absoluta = os.path.abspath(ruta_script)
        try:
            with open(ruta_script_absoluta, 'r') as archivo:
                codigo = archivo.read()
                print(f"\n--- Código de {ruta_script} ---\n")
                print(codigo)
                return codigo
        except FileNotFoundError:
            print("El archivo no se encontró.")
            return None

    def ejecutar_codigo(self, ruta_script):
        try:
            if os.name == 'nt':
                subprocess.Popen(['cmd', '/k', 'python', ruta_script])
            else:
                subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
        except Exception as e:
            print(f"Ocurrió un error al ejecutar el código: {e}")

    def mostrar_menu(self):
        while True:
            print("\n=== DASHBOARD DE PROGRAMACIÓN ORIENTADA A OBJETOS ===")
            for key in self.unidades:
                print(f"{key} - {self.unidades[key]}")
            print("0 - Salir")

            eleccion = input("Elige una unidad o '0' para salir: ")

            if eleccion == '0':
                print("Saliendo del Dashboard...")
                break
            elif eleccion in self.unidades:
                self.mostrar_sub_menu(
                    os.path.join(self.ruta_base, self.unidades[eleccion])
                )
            else:
                print("Opción no válida.")

    def mostrar_sub_menu(self, ruta_unidad):
        sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

        while True:
            print("\nSubmenú de Carpetas")
            for i, carpeta in enumerate(sub_carpetas, start=1):
                print(f"{i} - {carpeta}")
            print("0 - Regresar")

            opcion = input("Seleccione una opción: ")

            if opcion == '0':
                break
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(sub_carpetas):
                    self.mostrar_scripts(
                        os.path.join(ruta_unidad, sub_carpetas[indice])
                    )
                else:
                    print("Opción incorrecta.")
            except ValueError:
                print("Opción incorrecta.")

    def mostrar_scripts(self, ruta_sub_carpeta):
        scripts = [
            f.name for f in os.scandir(ruta_sub_carpeta)
            if f.is_file() and f.name.endswith('.py')
        ]

        while True:
            print("\nScripts disponibles")
            for i, script in enumerate(scripts, start=1):
                print(f"{i} - {script}")
            print("0 - Regresar")

            opcion = input("Seleccione un script: ")

            if opcion == '0':
                break
            try:
                indice = int(opcion) - 1
                if 0 <= indice < len(scripts):
                    ruta = os.path.join(ruta_sub_carpeta, scripts[indice])
                    codigo = self.mostrar_codigo(ruta)
                    if codigo:
                        ejecutar = input("¿Ejecutar script? (1: Sí / 0: No): ")
                        if ejecutar == '1':
                            self.ejecutar_codigo(ruta)
                else:
                    print("Opción incorrecta.")
            except ValueError:
                print("Opción incorrecta.")


# ------------------------------
# Programa principal
# ------------------------------
if __name__ == "__main__":
    dashboard = Dashboard()
    dashboard.mostrar_menu()
