import flet as ft
from rutas import manejar_ruta


def main(page: ft.Page):
    
    # Cambia la ruta utilizando el manejador de router.py
    page.on_route_change = lambda e: manejar_ruta(page, e.route)
    page.go("/pantalla_1")

ft.app(target=main)

    