# 🐳 startDocker

![Python](https://shields.io)
![Platform](https://shields.io)
![DockerLabs](https://shields.io)

> **Automatiza por completo la preparación y el despliegue de máquinas de [DockerLabs](https://dockerlabs.es) con un solo comando.**

**startDocker** es una herramienta CLI escrita en Python diseñada específicamente para los laboratorios de hacking ético descargados desde **DockerLabs** (la plataforma creada por **El Pingüino de Mario**). Olvídate de crear carpetas manualmente, mover archivos `.zip`, descomprimir contenedores o lidiar con permisos de `root`.

---

## ✨ Características principales

* 📁 **Entorno de trabajo estructurado:** Crea automáticamente la jerarquía de carpetas por nivel de dificultad (`muyfacil`, `facil`, `medio`, `dificil`) junto con subdirectorios listos para auditar (`content`, `exploit`, `nmap`).
* 📦 **Gestión automática del laboratorio:** Localiza el `.zip` en tu carpeta `~/Descargas`, lo traslada a su directorio correspondiente, lo descomprime y limpia el archivo comprimido residual.
* 🔐 **Control inteligente de permisos:** Aunque el script requiere `sudo` para levantar Docker, detecta automáticamente tu usuario real (`SUDO_USER`) para que todas las carpetas te pertenezcan y puedas trabajar sin restricciones.
* 🚀 **Despliegue instantáneo:** Ejecuta de forma transparente el script `auto_deploy.sh` del laboratorio para dejar la máquina lista para atacar.

---

## 📂 Estructura de directorios generada

Al ejecutar el script, tu espacio de trabajo quedará organizado de forma limpia en tu directorio personal:

```text
/home/<tu_usuario>/Documentos/Hacking/DockerLabs/
├── muyfacil/
├── facil/
│   └── <nombre_maquina>/
│       ├── content/   # Archivos del laboratorio (.tar, auto_deploy.sh)
│       ├── exploit/   # Scripts, payloads y pruebas de concepto
│       └── nmap/      # Escaneos de puertos y enumeración
├── medio/
└── dificil/
```

---

## 🛠️ Requisitos previos

* **Sistema operativo:** Linux (Kali Linux, Parrot OS, Ubuntu, Debian, etc.).
* **Python 3** instalado.
* **Docker** (`docker.io`) y utilidad `unzip` instalados en el sistema.
* Archivo `.zip` descargado desde [dockerlabs.es](https://dockerlabs.es) ubicado en `~/Descargas/`.

---

## 📥 Instalación

Clona este repositorio en tu máquina local y dale permisos de ejecución:

```bash
git clone https://github.com/cyberhex80/startDocker.git
cd startDocker
chmod +x startDocker.py
```

*(Opcional)* Si quieres ejecutarlo desde cualquier ruta del sistema como un comando más:

```bash
sudo cp startDocker.py /usr/local/bin/startDocker
```

---

## 🚀 Uso y parámetros

El script debe ejecutarse con privilegios de administrador (`sudo`) para poder desplegar el contenedor de Docker.

```bash
sudo python3 startDocker.py -f <archivo.zip> -m <dificultad> [-d <directorio>]
```

### Flags disponibles

| Parámetro | Versión larga | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| `-f` | `--filename` | **Sí** | Nombre del archivo `.zip` descargado en `~/Descargas` (ej. `library.zip`). |
| `-m` | `--dificultad` | **Sí** | Dificultad de la máquina (`MuyFacil`, `Facil`, `Medio` o `Dificil`). |
| `-d` | `--directory` | No | Nombre personalizado para la carpeta de la máquina *(por defecto usa el nombre del `.zip`)*. |
| `-h` | `--help` | No | Muestra el menú de ayuda del script. |

---

## 💡 Ejemplos

**1. Despliegue estándar (usa el nombre del `.zip` como carpeta):**
```bash
sudo python3 startDocker.py -f pinguinazo.zip -m Facil
```

**2. Despliegue especificando un nombre personalizado para la carpeta:**
```bash
sudo python3 startDocker.py -f balujump.zip -m Medio -d Maquina_BaluJump
```

---

## 🙏 Créditos

* Script desarrollado por **[cyberhex80](https://github.com)**.
* Diseñado exclusivamente para los laboratorios de **[DockerLabs](https://dockerlabs.es)**, proyecto creado por **El Pingüino de Mario**.

---

## ⚠️ Aviso legal

Esta herramienta está pensada únicamente para fines educativos y entornos controlados de laboratorio. El autor no se hace responsable del mal uso que pueda darse a este software.

