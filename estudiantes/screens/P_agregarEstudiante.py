import flet as ft
import re
from utils.archivo import cargar_datos, guardar_datos
from utils.estados import estado_manager
def P_AgregarEstudiante(page):

    def guardar_Estudiante(nombre,edad,primer_examen,segundo_examen,tercer_examen):
        nota_final="none"
        if primer_examen !="" and segundo_examen!="" and tercer_examen !="":
            nota_final= (int(primer_examen) + int(segundo_examen) + int(tercer_examen))/3
        estudiante={
            "nombre": nombre,
            "edad":edad,
            "examenes":[primer_examen,segundo_examen,tercer_examen],
            "nota Final": nota_final
        }
        datos= cargar_datos()
        datos[estado_manager.get_estado("grupo_actual")][estado_manager.get_estado("letra_actual")].append(estudiante)
        guardar_datos(datos)
        
    
    estado= estado_manager.get_estado("datos_estudiantes")

    nombre = ft.TextField(label="ingrese nombre",width=500,value=estado["nombre"] )
    edad = ft.TextField(label="ingrese la edad", max_length=2,width=500,value=estado["edad"])
    primer_examen = ft.TextField(label="ingrese primer examen", max_length=2,width=500,value=estado["examenes"][0])
    segundo_examen = ft.TextField(label="ingrese segundo examen", max_length=2,width=500,value=estado["examenes"][1])
    tercer_examen = ft.TextField(label="ingrese tercer examen", max_length=2,width=500,value=estado["examenes"][2])


    page.add(ft.Column([
        nombre,edad,primer_examen,segundo_examen,tercer_examen,
        ft.ElevatedButton("Volver a Estudiantes", on_click=lambda e: page.go("/pantalla_2")),
        ft.ElevatedButton("Guardar",on_click=lambda e: guardar_Estudiante(nombre.value,edad.value,primer_examen.value,segundo_examen.value,tercer_examen.value)),
    ]))
    page.update()
    

