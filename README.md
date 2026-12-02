
# JobScraper Perú

Plataforma de búsqueda, análisis y comparación inteligente de ofertas
laborales en Perú mediante técnicas de Web Scraping, que facilita la
identificación de oportunidades laborales según el perfil profesional
del usuario.

## Demo en vivo

- [Probar JobScraper](https://nimble-wisp-79fad1.netlify.app)
- [Documentación de la API](https://jobscraper-hwhn.onrender.com/docs)

> El backend utiliza una instancia gratuita de Render, por lo que
> la primera solicitud puede tardar en responder después de un
> periodo de inactividad.

## Problemática

La búsqueda de empleo en plataformas digitales puede resultar
ineficiente debido a la dispersión de ofertas laborales, la saturación
de información y la dificultad para encontrar oportunidades que
coincidan con el perfil profesional del postulante.

## Solución

JobScraper centraliza ofertas laborales de diferentes portales,
procesa la información obtenida y facilita su análisis mediante
filtros personalizados, criterios de compatibilidad y herramientas
de comparación.

## Funcionalidades

- Extracción de ofertas laborales mediante Web Scraping.
- Integración de ofertas de LinkedIn y Computrabajo.
- Búsqueda por puesto y ubicación.
- Filtrado por rango salarial y modalidad de trabajo.
- Personalización según habilidades profesionales.
- Evaluación de compatibilidad con el perfil del usuario.
- Comparación de ofertas laborales.
- Almacenamiento de información en PostgreSQL.
- Interfaz web interactiva.

## Capturas del sistema

### Dashboard principal
![Dashboard](docs/dashboard.png)

### Búsqueda de ofertas laborales
![Busqueda](docs/busqueda.png)

### Filtros personalizados
![Filtros](docs/filtros.png)

### Comparación de ofertas
![Comparacion](docs/comparacion.png)

## Tecnologías utilizadas

| Capa | Tecnologías |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Backend | Python, FastAPI, Uvicorn |
| Web Scraping | Requests, BeautifulSoup, LXML |
| Base de datos | PostgreSQL, Supabase, Psycopg2 |
| Comunicación | API REST, Axios |
| Control de versiones | Git, GitHub |
| Despliegue frontend | Netlify |
| Despliegue backend | Render |

## Arquitectura del sistema

```mermaid
flowchart TD
    U[Usuario] --> F[React + Vite - Netlify]
    F <-->|API REST / Axios| B[FastAPI - Render]
    B --> S[Motor de Web Scraping]
    S --> L[LinkedIn]
    S --> C[Computrabajo]
    B --> A[Análisis y compatibilidad]
    B <--> D[(PostgreSQL - Supabase)]
    G[GitHub] -. Despliegue continuo .-> F
    G -. Despliegue continuo .-> B
```

## Estructura del proyecto

```text
JobScraper/
├── backend/
│   ├── analyzer/
│   ├── api/
│   │   ├── main.py
│   │   └── routes.py
│   ├── database/
│   ├── scraper/
│   │   └── parsers/
│   ├── config.py
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
├── .gitignore
└── README.md
```

## Instalación y ejecución local

### Requisitos

- Python 3.11
- Node.js y npm
- Git
- Base de datos PostgreSQL

### 1. Clonar el repositorio

```bash
git clone https://github.com/Diana250705/JobScraper.git
cd JobScraper
```

### 2. Configurar el backend

Instalar las dependencias:

```bash
python -m pip install -r backend/requirements.txt
```

Crear un archivo `.env` en la raíz del proyecto:

```env
DATABASE_URL=tu_cadena_de_conexion
```

Ejecutar el servidor:

```bash
python -m uvicorn backend.api.main:app --host 0.0.0.0 --port 8000
```

### 3. Configurar el frontend

Abrir otra terminal:

```bash
cd frontend
npm install
```

Crear un archivo `.env` dentro de frontend:

```env
VITE_API_URL=http://localhost:8000/api
```

Ejecutar la aplicación:

```bash
npm run dev
```

## API REST

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /health | Verificar el estado del servidor |
| POST | /api/scrape | Buscar y analizar ofertas laborales |
| POST | /api/compare | Comparar ofertas seleccionadas |
| DELETE | /api/cache | Limpiar resultados temporales |

## Seguridad y configuración

- Gestión de credenciales mediante variables de entorno.
- Exclusión de archivos sensibles mediante .gitignore.
- Configuración de CORS para desarrollo y producción.
- Comunicación mediante HTTPS en producción.

## Despliegue

El sistema se encuentra desplegado mediante servicios en la nube:

- Netlify: alojamiento del frontend.
- Render: ejecución del backend.
- Supabase: gestión de la base de datos PostgreSQL.
- GitHub: control de versiones y despliegue continuo.

## Aprendizajes obtenidos

- Desarrollo de aplicaciones Full Stack.
- Implementación de APIs REST.
- Extracción y procesamiento de datos mediante Web Scraping.
- Integración de bases de datos en la nube.
- Gestión segura de variables de entorno.
- Configuración de despliegues automáticos.
- Resolución de problemas de dependencias y compatibilidad.
- Integración de servicios mediante CORS.

## Autora

**Diana Karolina Ortega Tocas**

Estudiante de Ingeniería de Sistemas e Informática.

- [GitHub](https://github.com/Diana250705)