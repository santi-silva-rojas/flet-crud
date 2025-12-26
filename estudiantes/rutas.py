import flet as ft
from flet_core.template_route import TemplateRoute
from screens.pantalla_1 import pantalla_1
from screens.pantalla_2 import pantalla_2
from screens.P_AgregarGrupo import P_AgregarGrupo
from screens.P_agregarEstudiante import P_AgregarEstudiante
from screens.P_eliminarGrupo import P_eliminarGrupo

# Diccionario de pantallas
pantallas = {
    "/pantalla_1": pantalla_1,
    "/pantalla_2": pantalla_2,
    "/p_agregargrupo": P_AgregarGrupo,
    "/p_agregarestudiante": P_AgregarEstudiante,
    "/p_eliminargrupo": P_eliminarGrupo,
}

# Función para manejar cambios de ruta
def manejar_ruta(page, ruta):
    troute = TemplateRoute(ruta)
    if troute.match("/pantalla_2/:grupo/:letra"):
        pantalla_2(page, troute.grupo, troute.letra)
    elif ruta in pantallas:
        page.controls.clear()
        pantallas[ruta](page)
        page.update()
    else:
        page.controls.clear()
        page.add(ft.Text("Ruta no encontrada"))
        page.update()
