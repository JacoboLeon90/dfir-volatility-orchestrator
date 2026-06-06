import subprocess
import os
import sys
from datetime import datetime

# CONFIGURACIÓN DEL LABORATORIO

# Ruta al archivo de memoria RAM que vamos a investigar

ARCHIVO_MEMORIA = "MemoryDump_Lab1.raw"

# Ruta al ejecutable o script de Volatility 3

VOLATILITY_PATH = os.path.join("volatility3", "vol.py")

# Lista de plugins esenciales que queremos automatizar

PLUGINS_FORENSES = {
    "Procesos Activos": "windows.pslist",
    "Conexiones de Red": "windows.netscan",
    "Inyecciones de Código (Malfind)": "windows.malfind",
    "Comandos Ejecutados": "windows.cmdline"
}

def ejecutar_plugin(plugin_name):
    """Lanza Volatility en segundo plano y captura la salida."""
    print(f"⏳ Ejecutando análisis forense con: {plugin_name}...")
    
    # Construimos el comando: python vol.py -f archivo.raw plugin

    comando = [sys.executable, VOLATILITY_PATH, "-f", ARCHIVO_MEMORIA, plugin_name]
    
    try:

        # Lanzamos el subproceso en segundo plano

        resultado = subprocess.run(comando, capture_output=True, text=True, check=True)
        return resultado.stdout
    except subprocess.CalledProcessError as e:
        return f"[!] Error al ejecutar el plugin {plugin_name}: {e.stderr}"
    except FileNotFoundError:
        return f"[!] Error: No se encontró Volatility o el archivo de memoria."

def generar_reporte():
    print("=" * 60)
    print("🕵️‍♂️ INICIANDO ORQUESTRADOR FORENSE DE MEMORIA RAM")
    print("=" * 60)
    
    # Creamos el nombre del archivo del reporte con la fecha actual

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo_reporte = f"Reporte_Forense_{timestamp}.md"
    
    with open(archivo_reporte, "w", encoding="utf-8") as f:

        # Cabecera del reporte en Markdown

        f.write(f"# 🔍 REPORTE AUTOMATIZADO DE ANÁLISIS FORENSE (DFIR)\n\n")
        f.write(f"* **Fecha del Análisis:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"* **Archivo de Memoria Auditado:** `{ARCHIVO_MEMORIA}`\n\n")
        f.write("---\n\n")
        
        # Iteramos sobre cada plugin, lo ejecutamos y guardamos el resultado

        for titulo, plugin in PLUGINS_FORENSES.items():
            print(f"[+] Iniciando bloque: {titulo}")
            f.write(f"## 📊 {titulo} ({plugin})\n")
            
            salida_analisis = ejecutar_plugin(plugin)
            
            # Formateamos el resultado como bloque de código para que sea legible

            f.write("```text\n")
            f.write(salida_analisis if salida_analisis.strip() else "No se encontraron hallazgos o la salida está vacía.")
            f.write("\n```\n\n")
            f.write("---\n\n")
            
    print(f"\n✨ ¡Análisis finalizado con éxito! Reporte generado en: {archivo_reporte}")

if __name__ == "__main__":

    # Verificación rápida de laboratorio antes de arrancar

    if not os.path.exists(ARCHIVO_MEMORIA):
        print(f"⚠️  [Aviso] No se encuentra el archivo '{ARCHIVO_MEMORIA}' en esta carpeta.")
        print("El script se creará correctamente, pero necesitará un volcado real para extraer datos.")
        print("-" * 60)
    
    generar_reporte()