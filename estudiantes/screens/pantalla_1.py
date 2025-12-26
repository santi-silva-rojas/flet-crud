import flet as ft
from utils.archivo import cargar_datos
from utils.estados import estado_manager

def pantalla_1(page):
    def seleccionar_grupo(grupo,letra):
        
        estado_manager.set_grupo(grupo)
        estado_manager.set_letra(letra)
        page.go("/pantalla_2")


    def agregar_grupo(e):
        page.go("/p_agregargrupo")  # Navega a la pantalla de agregar grupo

    def eliminar_grupo(e):
       page.go("/p_eliminargrupo")  # Navega a la pantalla de eliminar grupo

    # Limpiar controles de la página antes de agregar nuevos elementos
    page.controls.clear()

    # Agregar botones de "Agregar grupo" y "Eliminar grupo"
    page.add(ft.Row([
        ft.ElevatedButton("Agregar grupo", on_click=lambda e:agregar_grupo(e)),  # Eliminar lambda y solo pasar la función
        ft.ElevatedButton("Eliminar grupo", on_click=lambda e:eliminar_grupo(e))
    ]))

    datos= cargar_datos()
    for grupos in datos:
        for letra in datos[grupos]:
            page.controls.append(
            ft.ListTile(title=ft.Text(f"{grupos}{letra}"), on_click=lambda e, g=grupos, l = letra: seleccionar_grupo(g,l))
        )
    page.update()
