# Proyecto de Gestión Académica - Django

Este proyecto es una plataforma de gestión académica desarrollada en Django como parte de un ejercicio grupal. El objetivo es modelar y gestionar las relaciones entre estudiantes, cursos y profesores.

## Contexto

Una startup educativa está desarrollando una plataforma de gestión académica en Django. El equipo necesita modelar las relaciones entre estudiantes, cursos, profesores y evaluaciones, asegurando que la estructura sea escalable y siga las mejores prácticas de Django ORM.

## Requisitos del Modelo de Datos

### Relación Muchos a Uno (ForeignKey)
- Un `Profesor` puede impartir varios `Cursos`.
- Un `Curso` pertenece a un solo `Profesor`.
- La relación implementa borrado en cascada (`on_delete=models.CASCADE`).

### Relación Muchos a Muchos (ManyToManyField) con Entidad Intermedia
- Los `Estudiantes` pueden inscribirse en varios `Cursos`.
- Un `Curso` tiene múltiples `Estudiantes`.
- La relación se gestiona a través de una entidad intermedia `Inscripcion` que incluye:
    - Fecha de inscripción.
    - Estado de la inscripción (Activo o Finalizado).
    - Nota final (opcional).

### Relación Uno a Uno (OneToOneField)
- Cada `Estudiante` tiene un `Perfil` único con información adicional:
    - Biografía.
    - Foto de perfil.
    - Redes sociales.

## Implementación en Django

1.  **Proyecto y Aplicación**: Se creó un proyecto Django con una aplicación llamada `academico`.
2.  **Modelos**: Los modelos (`Profesor`, `Curso`, `Estudiante`, `Inscripcion`, `Perfil`) están definidos en `academico/models.py`.
3.  **Migraciones**: Se han generado y aplicado las migraciones para crear el esquema de la base de datos.
