import subprocess
from pathlib import Path
import sys
import os
import argparse
import time

#Variable Global
user = os.environ.get("SUDO_USER") or os.getlogin()

def crear_directorio(directorio, dificultad):
    subcarpetas = ["content", "exploit", "nmap"]

    for sub in subcarpetas:
        ruta_subcarpeta = Path(f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/{sub}")
        if not ruta_subcarpeta.exists():
            ruta_subcarpeta.mkdir(parents=True)

def comprobar_root():
    if os.getuid() != 0:
        print("\n[!] Este script debe ejecutarse como root. Por favor, use 'sudo'.")
        sys.exit(1)

def comprobar_archivo_zip(archivo):
    ruta_archivo = Path(f"/home/{user}/Descargas/{archivo}")

    if not ruta_archivo.is_file():
        print(f"El archivo {archivo} no existe en la carpeta Descargas.")
        sys.exit(1)

def start_docker(archivo, directorio, dificultad):
    subprocess.run(["mv", f"/home/{user}/Descargas/{archivo}", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content"])
    subprocess.run(["unzip", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content/{archivo}", "-d", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content/"], stdout=subprocess.DEVNULL)
    subprocess.run(["rm", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content/{archivo}"])
    nombre_archivo_sin_extension = archivo.replace(".zip", "")
    subprocess.run(["chown", "-R", f"{user}:{user}", f"/home/{user}/Documentos/Hacking/DockerLabs"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["bash", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content/auto_deploy.sh", f"/home/{user}/Documentos/Hacking/DockerLabs/{dificultad}/{directorio}/content/{nombre_archivo_sin_extension}.tar"])

def parametros():
    parser = argparse.ArgumentParser(description="Script para iniciar Docker con un archivo .zip")
    parser.add_argument("-f", "--filename", required=True, dest="nombre_archivo", help="Nombre del archivo .zip a procesar")
    parser.add_argument("-d", "--directory", default=None, dest="directorio", help="Nombre de la carpeta que desea crear para tu entorno de trabajo (por defecto el nombre de la maquina)")
    parser.add_argument("-m", "--dificultad", dest="dificultad", help="Dificultad del laboratorio (MuyFacil, Facil, Medio o Dificil)")

    return parser.parse_args()

def main():
    args = parametros()
    nombre_archivo = args.nombre_archivo
    archivo_sin_extension = Path(nombre_archivo).stem
    directorio = args.directorio if args.directorio else archivo_sin_extension
    dificultad = args.dificultad

    dificultades = ["muyfacil", "facil", "medio", "dificil"]

    for dif in dificultades:
        ruta = Path(f"/home/{user}/Documentos/Hacking/DockerLabs/{dif}")

        if ruta.is_dir():
            pass
        else:
            ruta.mkdir(parents=True, exist_ok=True)

    if nombre_archivo is None or directorio is None or dificultad is None:
        print("\n[!] Por favor, proporcione todos los argumentos requeridos: -f, -d y -m o --help.")
        sys.exit(1)

    comprobar_root()
    crear_directorio(directorio, dificultad.lower())
    comprobar_archivo_zip(nombre_archivo)
    
    print(f"\n[+] Se ha creado el entorno de trabajo en /home/{user}/Documentos/Hacking/DockerLabs\n")
    time.sleep(3)

    start_docker(nombre_archivo, directorio, dificultad.lower())

if __name__ == "__main__":
    main()