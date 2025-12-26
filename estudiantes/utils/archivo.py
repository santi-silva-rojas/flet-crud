import json
import os

# Definir la ruta completa para el archivo
ruta_archivo = 'C:/Users/santi/OneDrive/Documents/project/colegio/estudiantes/registro_colegio.json'


# Cargar o crear los datos
def cargar_datos():
    # Verificar si el archivo existe
    if not os.path.exists(ruta_archivo):
        # Si no existe, crearlo e inicializar con datos vacíos
        with open(ruta_archivo, 'w',encoding="utf-8") as file:
            json.dump({}, file)
        print(f"Archivo creado en: {ruta_archivo}")
    
    # Cargar los datos del archivo
    with open(ruta_archivo, 'r') as file:
        return json.load(file)

# Guardar los datos en el archivo JSON
def guardar_datos(datos):
    with open(ruta_archivo, 'w',encoding="utf-8") as file:
        json.dump(datos, file, indent=4)
    print("Datos guardados exitosamente.")
