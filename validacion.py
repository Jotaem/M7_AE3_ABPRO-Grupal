import os
import django

# Configura el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'educa_plus.settings')
django.setup()

from academico.models import Profesor, Curso, Estudiante, Perfil, Inscripcion
from datetime import date

print("--- Limpiando la base de datos ---")
Profesor.objects.all().delete()
Curso.objects.all().delete()
Estudiante.objects.all().delete()
# Perfil and Inscripcion are deleted by cascade

print("\n--- 1. Creando Profesores ---")
profesor1 = Profesor.objects.create(nombre="Juan Pérez", email="juan.perez@example.com")
profesor2 = Profesor.objects.create(nombre="Ana Gómez", email="ana.gomez@example.com")
print(f"Creado: {profesor1}")
print(f"Creado: {profesor2}")

print("\n--- 2. Creando Cursos y asignando a Profesores ---")
curso_django = Curso.objects.create(nombre="Desarrollo Web con Django", descripcion="Curso completo de Django.", profesor=profesor1)
curso_python = Curso.objects.create(nombre="Python para principiantes", descripcion="Curso introductorio a Python.", profesor=profesor1)
curso_bd = Curso.objects.create(nombre="Bases de Datos con SQL", descripcion="Curso avanzado de SQL.", profesor=profesor2)
print(f"Creado: {curso_django} (Profesor: {curso_django.profesor.nombre})")
print(f"Creado: {curso_python} (Profesor: {curso_python.profesor.nombre})")
print(f"Creado: {curso_bd} (Profesor: {curso_bd.profesor.nombre})")

print("\n--- 3. Creando Estudiantes ---")
estudiante1 = Estudiante.objects.create(nombre="Carlos Ruiz", email="carlos.ruiz@example.com")
estudiante2 = Estudiante.objects.create(nombre="Laura Méndez", email="laura.mendez@example.com")
print(f"Creado: {estudiante1}")
print(f"Creado: {estudiante2}")

print("\n--- 4. Creando Perfiles para Estudiantes ---")
perfil1 = Perfil.objects.create(estudiante=estudiante1, biografia="Apasionado por la tecnología.", redes="@carlosruiz")
perfil2 = Perfil.objects.create(estudiante=estudiante2, biografia="Futura desarrolladora web.", redes="@lauramendez")
print(f"Creado: {perfil1}")
print(f"Creado: {perfil2}")

print("\n--- 5. Inscribiendo Estudiantes en Cursos ---")
inscripcion1 = Inscripcion.objects.create(estudiante=estudiante1, curso=curso_django)
inscripcion2 = Inscripcion.objects.create(estudiante=estudiante1, curso=curso_bd)
inscripcion3 = Inscripcion.objects.create(estudiante=estudiante2, curso=curso_django)
print(f"Creado: {inscripcion1}")
print(f"Creado: {inscripcion2}")
print(f"Creado: {inscripcion3}")

print("\n--- 6. Modificando estado y nota de una inscripción ---")
inscripcion1.estado = 'F'
inscripcion1.nota_final = 9.5
inscripcion1.save()
print(f"Actualizado: {inscripcion1} - Estado: {inscripcion1.get_estado_display()}, Nota: {inscripcion1.nota_final}")

print("\n--- Verificando relaciones ---")
print(f"Cursos del profesor {profesor1.nombre}: {[curso.nombre for curso in profesor1.cursos.all()]}")
print(f"Estudiantes en el curso {curso_django.nombre}: {[est.nombre for est in curso_django.estudiantes.all()]}")
print(f"Perfil del estudiante {estudiante1.nombre}: Biografía - '{estudiante1.perfil.biografia}'")

print("\n--- 7. Comprobando borrado en cascada (Profesor -> Curso) ---")
print(f"Número de cursos antes de borrar al profesor {profesor2.nombre}: {Curso.objects.count()}")
print(f"Borrando al profesor {profesor2.nombre}...")
profesor2.delete()
print(f"Número de cursos después de borrar al profesor: {Curso.objects.count()}")
print(f"Cursos restantes: {[curso.nombre for curso in Curso.objects.all()]}")

print("\n--- 8. Comprobando borrado en cascada (Curso -> Inscripcion) ---")
inscripciones_antes = Inscripcion.objects.filter(estudiante=estudiante1).count()
print(f"Inscripciones del estudiante {estudiante1.nombre} antes de borrar curso: {inscripciones_antes}")
print(f"Borrando el curso '{curso_python.nombre}'...")
curso_python.delete()
inscripciones_despues = Inscripcion.objects.filter(estudiante=estudiante1).count()
print(f"Inscripciones del estudiante {estudiante1.nombre} después de borrar curso: {inscripciones_despues}")
print(f"Cursos restantes: {[curso.nombre for curso in Curso.objects.all()]}")

print("\n--- Validación completada ---")