from database import SessionLocal, Grupo, Seccion, Estudiante

def obtener_sesion():
    return SessionLocal()

def agregar_grupo(nombre_grupo):
    session = obtener_sesion()
    nuevo_grupo = Grupo(nombre=nombre_grupo)
    session.add(nuevo_grupo)
    session.commit()
    session.close()

def obtener_grupos():
    session = obtener_sesion()
    grupos = session.query(Grupo).all()
    session.close()
    return grupos

# Similarmente, crea funciones para secciones y estudiantes.
