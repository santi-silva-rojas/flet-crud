import flet as ft
from utils.archivo import cargar_datos,guardar_datos
from utils.estados import estado_manager

def P_eliminarGrupo(page):
    

    def mostrar_confirmacion(grupo, letra):

        def confirmar(e):
            

            datos= cargar_datos()
            del datos[grupo][letra]
            guardar_datos(datos)

            page.dialog.open = False

            page.snack_bar = ft.SnackBar(
                ft.Text(f"Grupo {grupo} {letra.upper()} eliminado")
            )
            page.snack_bar.open = True
            datosPantalla()
            page.update()

        def cancelar(e):
            page.dialog.open = False
            page.update()

        dialogo = ft.AlertDialog(
            title=ft.Text("Confirmar eliminación"),
            content=ft.Text(
                f"¿Seguro deseas eliminar el grupo {grupo} {letra.upper()}?\n"
                "Esta acción no se puede deshacer."
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=cancelar),
                ft.ElevatedButton(
                    "Eliminar",
                    bgcolor=ft.colors.RED,
                    color=ft.colors.WHITE,
                    on_click=confirmar,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

        page.dialog = dialogo
        dialogo.open = True
        page.update()



    

    
    def datosPantalla():
        # Limpiar controles de la página antes de agregar nuevos elementos
        page.controls.clear()

        # Agregar botones de "Agregar grupo" y "Eliminar grupo"
        page.add(ft.Row([
        ft.Text(
        "ELIMINAR GRUPO",
        size=26,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
        )]))

        datos= cargar_datos()
        for grupos in datos:
            for letra in datos[grupos]:
                page.controls.append(
                ft.ListTile(title=ft.Text(f"{grupos}{letra}"), on_click=lambda e, g=grupos, l = letra: mostrar_confirmacion(g,l))
            )
        page.add(ft.Row([
            ft.ElevatedButton("Volver a Grupos", on_click=lambda e: page.go("/pantalla_1"))
        ]))
    datosPantalla()
    page.update()
