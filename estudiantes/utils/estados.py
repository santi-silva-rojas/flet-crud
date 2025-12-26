# utils/estado_manager.py

class estadoManager:
    def __init__(self):
        self.estado = {
            "grupo_actual": None,
            "letra_actual": None,
            "datos_estudiantes": {
                
                "nombre": "",
                "edad": "",
                "examenes":
                  [ "",
                    "",
                    ""
                    ],
                "nota_final": ""},
        }

    def set_grupo(self, grupo):
        self.estado["grupo_actual"] = grupo

    def set_letra(self, letra):
        self.estado["letra_actual"] = letra

    def set_datos_estudiantes(self, datos):
        self.estado["datos_estudiantes"] = datos

    def get_estado(self, clave=None):
        if clave:
            return self.estado.get(clave)
        return self.estado
    
estado_manager = estadoManager()


