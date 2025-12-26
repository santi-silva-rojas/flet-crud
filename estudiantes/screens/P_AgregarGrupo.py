import flet as ft
import re
from utils.archivo import cargar_datos, guardar_datos  # Importamos las funciones de archivo.py

def P_AgregarGrupo(page):


    # Función de validación
    def validar_entrada(e):
        # Filtrar para solo letras usando regex
        e.control.value = re.sub(r'[^A-Za-z]', '', e.control.value)
        page.update()

    def guardar_grupo(sel_grado,letra):
        datos=cargar_datos()
        datos[sel_grado]={}
        datos[sel_grado][letra]=[]
        
        guardar_datos(datos)
        page.controls.append(ft.Text(f"Agregado correctamente {sel_grado} {letra}.", size=20,color="Black600"))
        page.update()

    

    sel_Grado = ft.Dropdown(
    width=100,
    options=[
        ft.dropdown.Option("Primero"),
        ft.dropdown.Option("Segundo"),
        ft.dropdown.Option("Tercero"),
        ft.dropdown.Option("Cuarto"),
        ft.dropdown.Option("Quinto"),
        ft.dropdown.Option("Sexto"),
        ft.dropdown.Option("Septimo"),
        ft.dropdown.Option("Octavo"),
        ft.dropdown.Option("Noveno"),
        ft.dropdown.Option("Decimo"),
        ft.dropdown.Option("Once"),
    ],
    )

    letra = ft.TextField(label="ingrese la letra del curso", max_length=1,width=500, on_change=lambda e: validar_entrada(e))
    
    page.controls.clear()
    page.add(ft.Column([sel_Grado,letra,]))
    page.add(ft.Row([
        ft.ElevatedButton("Guardar",on_click=lambda e: guardar_grupo(sel_Grado.value,letra.value)),
        ft.ElevatedButton("Volver",on_click=lambda e: page.go("/pantalla_1")),
    ]))
    
    page.update()
