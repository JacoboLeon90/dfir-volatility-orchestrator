# 🕵️‍♂️ DFIR Volatility Orchestrator & Memory Analysis

[Español](#español) | [English](#english)

---

## Español

Este proyecto consiste en un **orquestador automatizado en Python** diseñado para agilizar las investigaciones de respuesta ante incidentes (DFIR). El script automatiza la ejecución de múltiples plugins de **Volatility 3** sobre volcados de memoria RAM (`.raw`), consolidando los hallazgos críticos en un único reporte forense en formato Markdown.

Adicionalmente, se incluye la resolución y el análisis de un caso práctico de infección por malware de tipo *Fileless*.

### 🚀 Características del Orquestador

* **Automatización Forense:** Ejecuta de forma secuencial análisis de procesos (`pslist`), conexiones de red (`netscan`), inyecciones de código (`malfind`) y líneas de comando (`cmdline`).
* **Modularidad:** Diseñado en Python utilizando `subprocess` para interactuar de forma eficiente con el framework de Volatility 3 en entornos virtuales.
* **Generación de Reportes:** Exporta los resultados limpios con marcas de tiempo para su integración directa en sistemas de gestión de incidentes del SOC.

### 🔬 Caso de Estudio: Análisis de Intrusión (MemLabs Lab 1)

Durante las pruebas del orquestador, se auditó un volcado de memoria RAM obteniendo los siguientes hallazgos forenses clave:

#### 🗺️ Árbol de Procesos Detectado
[604] explorer.exe (Interfaz de usuario)
   │
   ├── [1984] cmd.exe (Consola de comandos originada a las 14:34:54)
   │
   ├── [2424] mspaint.exe (Proceso señuelo visual lanzado a las 14:35:14)
   │
   └── [796] DumpIt.exe (Herramientas de rescate forense a las 14:37:54)

#### 🚨 Conclusiones de la Investigación
1. **Vector de Ataque:** La línea de comandos confirmó que la víctima (`Alissa Simpson`) abrió un archivo comprimido sospechoso (`Important.rar`) usando WinRAR (PID 1512).
2. **Técnica de Evasión (Masquerading):** Al extraer el contenido, el explorador de archivos desplegó un binario malicioso que simuló ser una imagen, abriendo `mspaint.exe` como distracción visual mientras ejecutaba una consola oculta en paralelo.
3. **Inyección en Memoria:** El plugin `malfind` detectó regiones de memoria con permisos de ejecución anómalos (`PAGE_EXECUTE_READWRITE`) en un proceso `svchost.exe` falso (PID 948) bajo el argumento inexistente `-k secsvcs`.
4. **Persistencia y Red:** El malware realizó una inyección cruzada en el servicio de red del Reproductor de Windows Media (`wmpnetwk.exe` - PID 1856) para evadir las restricciones del cortafuegos local y establecer persistencia silenciosa (mecanismo de *Beaconing* hacia el C2).

---

## English

This project features a **Python-based automated orchestrator** designed to streamline Digital Forensics and Incident Response (DFIR) investigations. The script automates the execution of multiple **Volatility 3** plugins over RAM memory dumps (`.raw`), consolidating critical findings into a single, comprehensive Markdown forensic report.

Additionally, it includes the walkthrough and technical analysis of a practical *Fileless* malware infection case.

### 🚀 Orchestrator Features

* **Forensic Automation:** Sequentially executes process analysis (`pslist`), network connections (`netscan`), code injections (`malfind`), and command-line arguments (`cmdline`).
* **Modularity:** Built in Python leveraging the `subprocess` module to efficiently interact with the Volatility 3 framework within virtual environments.
* **Report Generation:** Clean, timestamped Markdown outputs ready for direct integration into SOC incident management platforms.

### 🔬 Case Study: Intrusion Analysis (MemLabs Lab 1)

While testing the orchestrator, a volatile memory dump was audited, yielding the following key forensic findings:

#### 🗺️ Detected Process Tree
[604] explorer.exe (User Shell Environment)
   │
   ├── [1984] cmd.exe (Hidden command prompt spawned at 14:34:54)
   │
   ├── [2424] mspaint.exe (Visual decoy process launched at 14:35:14)
   │
   └── [796] DumpIt.exe (Forensic acquisition tool executed at 14:37:54)

#### 🚨 Investigation Conclusions
1. **Attack Vector:** Command-line logs confirmed the victim (`Alissa Simpson`) opened a suspicious compressed file (`Important.rar`) using WinRAR (PID 1512).
2. **Evasion Technique (Masquerading):** Upon extraction, the file explorer deployed a malicious binary masquerading as an image, opening `mspaint.exe` as a visual decoy while spawning a hidden console in the background.
3. **Memory Injection:** The `malfind` plugin flagged unbacked memory regions with anomalous execution permissions (`PAGE_EXECUTE_READWRITE`) inside a fake `svchost.exe` process (PID 948), running under the non-existent argument `-k secsvcs`.
4. **Persistence & Networking:** The malware performed a cross-process injection into the Windows Media Player Network Sharing Service (`wmpnetwk.exe` - PID 1856) to bypass local firewall restrictions and establish a silent persistence mechanism (*Beaconing* to its C2 server).

---

## 🛠️ Requisitos e Instalación / Requirements & Installation

1. Clone this repository / Clona este repositorio.
2. Download and set up Volatility 3 inside the project directory / Descarga y configura Volatility 3 dentro del directorio del proyecto.
3. Place the appropriate Windows symbol tables (windows.zip) into Volatility's symbol path / Coloca las tablas de símbolos de Windows correspondientes en la ruta de Volatility.
4. Run the orchestrator / Ejecuta el orquestador:
   python vol_orchestrator.py