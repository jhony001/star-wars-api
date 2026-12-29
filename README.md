# Star Wars GraphQL API

[![Django GraphQL CI](https://github.com/jhony001/star-wars-api/actions/workflows/ci.yml/badge.svg)](https://github.com/jhony001/star-wars-api/actions/workflows/ci.yml)

Muestra técnica de una API **GraphQL de sólo lectura** con Django, Strawberry y SQLite. Modela personajes, planetas y películas. Demuestra consultas tipadas, filtros, relaciones ORM, paginación y pruebas automatizadas.

El endpoint público permite consultar datos; las modificaciones se realizan mediante el panel administrativo autenticado de Django. No expone mutaciones.

## Arquitectura

- `core/models.py`: modelos relacionales y migraciones (FK y M2M).
- `core/schema.py`: tipos GraphQL, resolvers, mapeo de entidades y paginación.
- `starwars_api/urls.py`: rutas de GraphQL y administración.
- `core/tests/`: pruebas de modelos, HTTP, esquema, rendimiento de consultas y datos de ejemplo.

El resolver de personajes utiliza `select_related("homeworld")` y `prefetch_related("movies")` para evitar consultas N+1. Las listas tienen orden estable por clave primaria y un límite máximo de 100 elementos.

## Ejecutar localmente

Requiere Python 3.12 (versión usada en CI) y Git.

```bash
git clone https://github.com/jhony001/star-wars-api.git
cd star-wars-api
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.lock.txt
cp .env.sample .env
# Windows PowerShell: Copy-Item .env.sample .env
python manage.py migrate
python manage.py seed_sample_data
python manage.py runserver
```

- GraphQL: http://127.0.0.1:8000/graphql/
- Administración: http://127.0.0.1:8000/admin/ (ejecutar `python manage.py createsuperuser`).

El comando `seed_sample_data` es repetible y **no elimina registros existentes**. Úsalo sólo para poblar bases de desarrollo. Añade las relaciones de los registros de ejemplo si coinciden por nombre o título.

### Consulta de ejemplo

```graphql
query Characters($name: String, $limit: Int!, $offset: Int!) {
  characters(name: $name, limit: $limit, offset: $offset) {
    id
    name
    homeworld { name }
    movies { title releaseDate }
  }
}
```

Variables: `{"name":"Luke","limit":10,"offset":0}`.

También puedes consultar `character(id: Int!)`, `movies(title, limit, offset)`, `movie(id: Int!)`, `planets(limit, offset)` y `planet(id: Int!)`. Las búsquedas por nombre o título no distinguen mayúsculas de minúsculas. Los detalles inexistentes devuelven `null`.

Ejemplo sin herramientas adicionales, mediante una consulta GET:

```bash
curl -G 'http://127.0.0.1:8000/graphql/' --data-urlencode 'query={ characters(limit: 10) { name homeworld { name } } }'
```

Las peticiones POST desde navegadores deben respetar la protección CSRF de Django.

## Pruebas y calidad

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test --verbosity 2
```

El pipeline ejecuta estas verificaciones en cada push y pull request. Incluye pruebas de filtrado, relaciones, objetos inexistentes, paginación, rechazo de mutaciones, ausencia de N+1 para personajes y repetibilidad del comando de ejemplo.

## Configuración y límites

`.env` se carga automáticamente; las variables ya presentes en el entorno tienen prioridad. No publiques secretos.

- En desarrollo: `DEBUG=True`, `ALLOWED_HOSTS=localhost,127.0.0.1,[::1]`.
- Fuera de desarrollo: `DEBUG=False`, una clave secreta única de al menos 50 caracteres y hosts explícitos; servir por HTTPS.
- SQLite es suficiente para la muestra. Antes de producción: configurar base de datos apropiada, observabilidad, límites de tráfico y complejidad GraphQL, backups, TLS y despliegue.

Proyecto de demostración, no API oficial ni servicio de producción.
