# Star Wars GraphQL API

Una API GraphQL construida con Django y Strawberry para gestionar datos relacionados con el universo de Star Wars. Incluye modelos para planetas, películas y personajes, con relaciones ManyToMany y ForeignKey, y proporciona un endpoint GraphQL completo para consultar y filtrar datos.

## Descripción General

Este proyecto implementa una API basada en GraphQL para acceder a información sobre el universo Star Wars. Los usuarios pueden:
- Consultar personajes, películas y planetas
- Filtrar personajes por nombre y películas por título
- Explorar relaciones entre entidades (qué planetas aparecen en películas, a qué películas asistió cada personaje, de qué planeta es cada personaje)
- Acceder al panel de administración Django para gestionar datos

La arquitectura utiliza Django como framework web y Strawberry GraphQL para la capa GraphQL, proporcionando una interfaz moderna y tipada para acceder a los datos.

## Requisitos Previos

Asegúrate de tener instalado:
- **Python 3.10 o superior**
- **pip** (gestor de paquetes de Python)
- **Git** (para clonar el repositorio)

Para verificar que tienes Python instalado:
```bash
python --version
```

## Instalación y Configuración

### 1. Clonar el Repositorio

```bash
git clone <tu-repositorio-url>
cd starwars_api_project/starwars_api
```

### 2. Crear un Entorno Virtual

Se recomienda usar un entorno virtual para aislar las dependencias del proyecto:

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

Una vez activado, deberías ver `(venv)` al inicio de tu línea de comandos.

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

Las dependencias principales incluyen:
- **Django 5.2.9**: Framework web para Python
- **strawberry-graphql 0.287.2**: Librería para construir APIs GraphQL
- **strawberry-graphql-django 0.70.0**: Integración de Strawberry con Django

### 4. Configurar Variables de Entorno

Copia el archivo `.env.sample` a `.env` y configura los valores:

```bash
cp .env.sample .env
```

Abre `.env` y ajusta si es necesario (por defecto funciona en desarrollo):
```
SECRET_KEY=change-me-for-development
DEBUG=True
DB_PATH=db.sqlite3
```

Para producción, reemplaza `SECRET_KEY` con una clave segura y establece `DEBUG=False`.

### 5. Aplicar Migraciones

Las migraciones crean la estructura de la base de datos. Ejecuta:

```bash
python manage.py migrate
```

Deberías ver un mensaje como:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, core, sessions
Running migrations:
  Applying core.0001_initial... OK
  Applying core.0002_character_homeworld... OK
```

### 6. Crear Datos de Prueba (Opcional pero Recomendado)

Para poblar la base de datos con datos de ejemplo (3 planetas, 2 películas y 3 personajes):

```bash
python manage.py seed_sample_data
```

Salida esperada:
```
Sample data created:
  Planets: 3
  Movies: 2
  Characters: 3
```

### 7. Crear un Usuario Administrador (Opcional)

Para acceder al panel de administración Django (`/admin/`), crea un superusuario:

```bash
python manage.py createsuperuser
```

Se te pedirá:
- **Username:** (ej. `admin`)
- **Email:** (ej. `admin@example.com`)
- **Password:** (contraseña segura)

## Ejecutar el Servidor

Para iniciar el servidor de desarrollo en tu máquina local:

```bash
python manage.py runserver
```

Por defecto, el servidor se ejecutará en `http://127.0.0.1:8000/`.

Verás un mensaje como:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Endpoints Principales

- **GraphQL Endpoint:** `http://127.0.0.1:8000/graphql/`
  - Interfaz interactiva de Strawberry para escribir y probar queries
- **Django Admin:** `http://127.0.0.1:8000/admin/`
  - Panel de administración para gestionar datos (requiere credenciales de superusuario)

## Uso de la API GraphQL

### Estructura de Tipos

La API expone tres tipos principales:

#### **CharacterType**
```graphql
type Character {
  id: Int!
  name: String!
  height: String
  mass: String
  gender: String
  homeworld: Planet
  movies: [Movie!]!
}
```

#### **MovieType**
```graphql
type Movie {
  id: Int!
  title: String!
  opening_crawl: String!
  director: String!
  producers: String!
  release_date: String!
}
```

#### **PlanetType**
```graphql
type Planet {
  id: Int!
  name: String!
  climate: String
  terrain: String
}
```

### Queries Disponibles

#### 1. Listar Todos los Personajes

```graphql
query {
  characters {
    id
    name
    height
    gender
    homeworld {
      name
    }
    movies {
      title
    }
  }
}
```

#### 2. Filtrar Personajes por Nombre

Los filtros son **case-insensitive** y utilizan búsqueda parcial (contiene):

```graphql
query {
  characters(name: "Luke") {
    id
    name
    homeworld {
      name
    }
    movies {
      title
    }
  }
}
```

Ejemplos:
- `characters(name: "luke")` - encontrará "Luke Skywalker"
- `characters(name: "dar")` - encontrará "Darth Vader"
- `characters(name: "leia")` - encontrará "Leia Organa"

#### 3. Obtener un Personaje Específico por ID

```graphql
query {
  character(id: 1) {
    id
    name
    height
    mass
    gender
    movies {
      title
    }
  }
}
```

#### 4. Listar Todas las Películas

```graphql
query {
  movies {
    id
    title
    director
    release_date
    opening_crawl
  }
}
```

#### 5. Filtrar Películas por Título

```graphql
query {
  movies(title: "Hope") {
    id
    title
    director
    release_date
    opening_crawl
  }
}
```

#### 6. Listar Todos los Planetas

```graphql
query {
  planets {
    id
    name
    climate
    terrain
  }
}
```

#### 7. Obtener un Planeta Específico

```graphql
query {
  planet(id: 1) {
    id
    name
    climate
    terrain
  }
}
```

### Ejemplos de Queries Complejas

#### Obtener Personajes con Sus Películas y Planetas Natales

```graphql
query {
  characters {
    name
    homeworld {
      name
      climate
      terrain
    }
    movies {
      title
      director
      release_date
    }
  }
}
```

#### Buscar Personajes y Obtener Sus Películas

```graphql
query {
  characters(name: "Luke") {
    name
    height
    mass
    gender
    homeworld {
      name
    }
    movies {
      title
      director
    }
  }
}
```

#### Listar Películas con Sus Planetas

```graphql
query {
  movies {
    title
    director
    planets {
      name
      climate
    }
  }
}
```

## Estructura del Proyecto

```
starwars_api/
├── manage.py                          # Utilidad CLI de Django
├── requirements.txt                   # Dependencias del proyecto
├── .env.sample                        # Plantilla de variables de entorno
├── .gitignore                         # Archivo de ignorancia de Git
│
├── starwars_api/                      # Configuración principal de Django
│   ├── settings.py                    # Configuración de la aplicación
│   ├── urls.py                        # Rutas principales
│   ├── wsgi.py                        # Configuración WSGI para producción
│   └── asgi.py                        # Configuración ASGI
│
├── core/                              # Aplicación principal
│   ├── models.py                      # Modelos de datos (Character, Movie, Planet)
│   ├── schema.py                      # Esquema GraphQL con tipos y resolvers
│   ├── admin.py                       # Configuración del panel de administración
│   ├── apps.py                        # Configuración de la aplicación
│   │
│   ├── migrations/                    # Migraciones de la base de datos
│   │   ├── 0001_initial.py            # Creación de tablas iniciales
│   │   ├── 0002_character_homeworld.py# Adición del campo homeworld
│   │
│   ├── management/commands/           # Comandos personalizados de Django
│   │   └── seed_sample_data.py        # Comando para llenar la BD con datos de prueba
│   │
│   ├── tests/                         # Tests unitarios
│   │   ├── test_models.py             # Tests para los modelos
│   │   ├── test_queries.py            # Tests para las queries GraphQL
│   │   └── test_mutations.py          # Tests para las mutations (si las hay)
│   │
│   └── __pycache__/                   # Archivos compilados de Python (ignorado en Git)
│
├── scripts/                           # Scripts de utilidad
│   ├── query_characters.py            # Script para hacer queries POST
│   ├── query_characters_get.py        # Script para hacer queries GET
│   ├── query_movies.py                # Script para hacer queries de películas
│
└── db.sqlite3                         # Base de datos SQLite (ignorada en Git)
```

## Modelos de Datos

### Character
Representa un personaje del universo Star Wars.

**Campos:**
- `id`: Identificador único (auto-generado)
- `name`: Nombre del personaje (máx. 120 caracteres)
- `height`: Altura (opcional, máx. 10 caracteres)
- `mass`: Peso (opcional, máx. 10 caracteres)
- `gender`: Género (opcional, máx. 20 caracteres)
- `homeworld`: Planeta natal (ForeignKey a Planet, opcional)
- `movies`: Películas en las que aparece (ManyToMany con Movie)

### Movie
Representa una película del universo Star Wars.

**Campos:**
- `id`: Identificador único (auto-generado)
- `title`: Título de la película (máx. 200 caracteres, único)
- `opening_crawl`: Prólogo de apertura (TextField)
- `director`: Director (máx. 120 caracteres)
- `producers`: Productores (máx. 300 caracteres)
- `release_date`: Fecha de lanzamiento (DateField)
- `planets`: Planetas que aparecen en la película (ManyToMany con Planet)

### Planet
Representa un planeta del universo Star Wars.

**Campos:**
- `id`: Identificador único (auto-generado)
- `name`: Nombre del planeta (máx. 120 caracteres, único)
- `climate`: Clima (opcional, máx. 200 caracteres)
- `terrain`: Terreno (opcional, máx. 200 caracteres)

## Migraciones

Las migraciones controlan los cambios en la estructura de la base de datos. Para ver el estado de todas las migraciones:

```bash
python manage.py showmigrations
```

Para ver el estado de migraciones específicas de la aplicación `core`:

```bash
python manage.py showmigrations core
```

Si necesitas crear migraciones después de cambiar modelos:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Tests

Para ejecutar los tests del proyecto:

```bash
python manage.py test
```

O para tests específicos:

```bash
python manage.py test core.tests.test_models
python manage.py test core.tests.test_queries
```

## Notas de Desarrollo

- El servidor de desarrollo de Django **no es adecuado para producción**. Para desplegar, utiliza un servidor WSGI como Gunicorn o uWSGI.
- Los datos de prueba se pueden regenerar en cualquier momento ejecutando `python manage.py seed_sample_data` — esto eliminará datos anteriores y creará nuevos.
- Asegúrate de tener activado el entorno virtual antes de ejecutar comandos de Django.

## Solución de Problemas

### Error: `ModuleNotFoundError: No module named 'django'`
**Causa:** Las dependencias no están instaladas.
**Solución:** Activa el entorno virtual y ejecuta `pip install -r requirements.txt`.

### Error: `no such table: core_character`
**Causa:** Las migraciones no se han aplicado.
**Solución:** Ejecuta `python manage.py migrate`.

### Error de conexión a `http://127.0.0.1:8000/`
**Causa:** El servidor no está ejecutándose.
**Solución:** Asegúrate de ejecutar `python manage.py runserver` y que el terminal muestre "Starting development server...".

## Créditos y Licencia

Proyecto desarrollado como prueba técnica. Utiliza datos de ejemplo del universo Star Wars con fines educativos.
