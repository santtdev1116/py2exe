import os
import subprocess
import sys
import locale

def get_system_lang():
    # Detecta el idioma del sistema
    lang = locale.getdefaultlocale()[0]
    return "es" if lang and "es" in lang.lower() else "en"

def main():
    lang = get_system_lang()

    # Diccionario de textos
    msgs = {
        "es": {
            "welcome": "--- CONVERTIDOR DE PY A EXE (PyInstaller) ---",
            "get_file": "Arrastra el archivo .py aquí o escribe su ruta: ",
            "get_icon": "¿Quieres añadir un icono? (.ico) [Enter para saltar]: ",
            "get_name": "Nombre del ejecutable [Enter para nombre original]: ",
            "get_console": "¿Deseas que se vea la consola negra al abrir el EXE? (s/n): ",
            "working": "\nTrabajando... esto puede tardar un minuto.",
            "success": "\n¡Listo! El archivo está en la carpeta 'dist'.",
            "error": "Ocurrió un error: ",
            "not_found": "Archivo no encontrado."
        },
        "en": {
            "welcome": "--- PY TO EXE CONVERTER (PyInstaller) ---",
            "get_file": "Drag the .py file here or type its path: ",
            "get_icon": "Do you want to add an icon? (.ico) [Enter to skip]: ",
            "get_name": "Executable name [Enter for original name]: ",
            "get_console": "Should the console be visible? (y/n): ",
            "working": "\nWorking... this may take a minute.",
            "success": "\nDone! Your file is in the 'dist' folder.",
            "error": "An error occurred: ",
            "not_found": "File not found."
        }
    }

    t = msgs[lang]

    print(t["welcome"])

    # 1. Obtener archivo Python
    py_path = input(t["get_file"]).strip().replace('"', '').replace("'", "")
    if not os.path.exists(py_path):
        print(t["not_found"])
        return

    # 2. Obtener Icono
    icon_path = input(t["get_icon"]).strip().replace('"', '').replace("'", "")
    
    # 3. Obtener Nombre
    exe_name = input(t["get_name"]).strip()

    # 4. Consola visible o no
    show_console = input(t["get_console"]).lower()
    
    # Construcción del comando
    # --onefile: Empaqueta todo en un solo archivo .exe
    cmd = ["pyinstaller", "--onefile"]

    if show_console in ['n', 'no']:
        cmd.append("--windowed") # No muestra consola

    if icon_path and os.path.exists(icon_path):
        cmd.extend(["--icon", icon_path])

    if exe_name:
        cmd.extend(["--name", exe_name])

    cmd.append(py_path)

    # Ejecución
    print(t["working"])
    try:
        # shell=True es necesario en algunos sistemas Windows para llamar a pyinstaller
        subprocess.run(cmd, check=True)
        print(t["success"])
    except Exception as e:
        print(f"{t['error']} {e}")

if __name__ == "__main__":
    main()