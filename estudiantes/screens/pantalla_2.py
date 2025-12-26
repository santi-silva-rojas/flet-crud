import flet as ft
from utils.archivo import cargar_datos
from utils.estados import estado_manager

def pantalla_2(page):
    datos = cargar_datos()
    grupo_actual = estado_manager.get_estado("grupo_actual")
    letra_actual = estado_manager.get_estado("letra_actual")
    
    # Asegura que grupo_actual y letra_actual tengan un valor válido
    
    def seleccionar_estudiante(es):
        estado_manager.set_datos_estudiantes(es)
        page.go("/p_agregarestudiante")

    def agregar_estudiante(e):
        page.controls.clear()
        page.go("/p_agregarestudiante")
        
    def eliminar_estudiante(e):
        page.controls.clear()

    page.controls.clear()
    if grupo_actual and letra_actual:
        for estudiantes in datos[grupo_actual][letra_actual]:
            page.controls.append(
            ft.ListTile(title=ft.Text(estudiantes),on_click=lambda e, es = estudiantes: seleccionar_estudiante(es))
        )
    page.update()
    page.add(ft.Row([
        ft.ElevatedButton("Volver a Grupos", on_click=lambda e: page.go("/pantalla_1")),
        ft.ElevatedButton("Agregar estudiante", on_click=agregar_estudiante)
    ]))
    page.update()

   