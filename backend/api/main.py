from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router

# Inicialización de la aplicación FastAPI
app = FastAPI(
    title="JobScraper Perú API",
    description="Scraping de portales laborales peruanos",
    version="1.0.0",
)

# Configuración de CORS para desarrollo y producción
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "https://nimble-wisp-79fad1.netlify.app",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusión de las rutas principales
app.include_router(router)


# Ruta de salud para verificar el estado de la API
@app.get("/health")
def health():
    return {"status": "ok"}
