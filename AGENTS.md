# Reglas del repositorio

Ejercicios de las guías de Python de la formación del SENA (ADSO). Cada guía tiene su carpeta: fundamentos, funciones y clases, APIs con Flask y una API con base de datos, migraciones y JWT.

## Bases de datos (regla número uno, por encima de todas)

- Jamás se borra una base de datos: ni producción, ni staging, ni local, ni la de pruebas. Nada de `DROP DATABASE`, `DROP TABLE`, `TRUNCATE`, `DELETE` sin `WHERE`, `docker compose down -v`, `docker volume rm`, `supabase db reset`, `flyway clean`, borrar un archivo `.sqlite` ni migraciones que eliminen tablas o columnas con datos. Si una tarea parece necesitarlo, se para y se le pregunta al dueño del repo; nada más lo autoriza.
- Migraciones, datos nuevos y CRUD completo se prueban solo en una base de pruebas aparte: mismo esquema (aplicando las migraciones) y llena solo con datos inventados. Nada de datos reales, ni copias de ellos, ni datos parecidos. Si algo falla ahí, a la base original no le pasa nada.
- Las pruebas nunca se conectan a la base real: usan una base en memoria o su propia variable de conexión de pruebas, y fallan si esa variable falta.
- Antes de cualquier cambio de esquema en una base real, respaldo verificado.

## Comandos

- No hay pruebas automáticas; se prueba a mano corriendo cada ejercicio: `python guia1_python/01_hola_memoria.py`.
- Guía 3: `pip install flask flask-cors python-dotenv` y `python guia3_python/01_server.py` (puerto 5000, en 127.0.0.1). Los ejercicios 05 a 07 leen `.env`: copiar `guia3_python/.env.example` (o el de `evidencia/`) como `.env`.
- Guía 4: `pip install flask flask-sqlalchemy flask-migrate flask-jwt-extended python-dotenv`, luego `cd guia4_python`, definir `JWT_SECRET_KEY` en `.env` (sin ella la app no arranca), `flask --app app db upgrade` y `python app.py`.
- Entregar: `node ~/repos/herramientas/skills/git/entregar.js "tipo: descripción"`.

## Reglas

- Todo en español: commits, PR, issues y mensajes que imprime cada ejercicio.
- Una funcionalidad por rama y por PR, con su issue; commits `tipo: descripción`.
- Nada de force, reset --hard, amend ni rebase sobre lo publicado; se corrige con `git revert`.
- Sin atribución a herramientas de IA en commits, PRs ni archivos. `CLAUDE.md` y `.claude/` nunca se suben.
- Archivos de código de máximo 700 líneas y casi sin comentarios.
- El `.env` real no se sube.
- Se construye lo que pide la guía, con la estructura de carpetas y los nombres que enseña, sin agregar funcionalidades que la guía no pide.
- El código modelo de la guía solo sirve de referencia; nunca se copia.
- Comentarios y textos mínimos, con redacción natural.
- Cada ejercicio es un archivo que corre solo, nombrado `NN_tema.py` según el paso de la guía; las variantes del mismo paso llevan número al final (`02_decisiones2.py`).
- Los servidores de prueba se corren en `127.0.0.1` y se apagan al terminar.

## Estructura

- `guia1_python/`: variables, decisiones, ciclos, listas, tuplas y diccionarios; cierra con `08_producto_concesionario.py`.
- `guia2_python/`: funciones, alcance, clases, métodos, herencia y excepciones; cierra con `08_producto_inventario.py`.
- `guia3_python/`: servidor Flask, rutas, JSON, POST, configuración por entorno y arquitectura por capas.
- `guia3_python/evidencia/07_producto_api.py`: API de productos entregada como evidencia.
- `guia4_python/app.py`: arma la app, carga el entorno y registra el blueprint en `/api`.
- `guia4_python/models.py`: modelos `Usuario` y `Producto` con SQLAlchemy.
- `guia4_python/routes.py`: registro, listado y login de usuarios con JWT, y creación de productos que exige el token.
- `guia4_python/servicios.py`: guarda en la base y deshace el cambio si falla; las rutas no tocan `db.session`.
- `guia4_python/migrations/`: migraciones de Alembic (Flask-Migrate).
