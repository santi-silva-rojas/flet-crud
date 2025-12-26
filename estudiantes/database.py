from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()

# Configurar conexión a SQLite
DATABASE_URL = "sqlite:///colegio.db"
engine = create_engine(DATABASE_URL, echo=True)

# Sesión para interactuar con la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Modelos de base de datos
class Grupo(Base):
    __tablename__ = "grupos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
    secciones = relationship("Seccion", back_populates="grupo")

class Seccion(Base):
    __tablename__ = "secciones"
    id = Column(Integer, primary_key=True, index=True)
    letra = Column(String, nullable=False)
    grupo_id = Column(Integer, ForeignKey("grupos.id"))
    grupo = relationship("Grupo", back_populates="secciones")
    estudiantes = relationship("Estudiante", back_populates="seccion")

class Estudiante(Base):
    __tablename__ = "estudiantes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    edad = Column(Integer)
    nota_examen_1 = Column(Integer, nullable=True)
    nota_examen_2 = Column(Integer, nullable=True)
    nota_examen_3 = Column(Integer, nullable=True)
    nota_final = Column(Integer, nullable=True)
    seccion_id = Column(Integer, ForeignKey("secciones.id"))
    seccion = relationship("Seccion", back_populates="estudiantes")

# Crear las tablas
Base.metadata.create_all(bind=engine)
