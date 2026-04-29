# ============================================
# PROYECTO: API BANCO DE SANGRE (BLOOD BANK)
# ============================================
# Dominio: Banco de Sangre (Donors, Donations, Blood Types, Requests)
# ============================================

from fastapi import FastAPI, HTTPException

# ============================================
# TODO 1: CONFIGURACIÓN DE LA APP
# ============================================
app = FastAPI(
    title="Blood Bank Management API",
    description="Sistema de gestión para donantes y solicitudes de hemoderivados",
    version="1.0.0"
)

# Datos de ejemplo (Simulación de base de datos)
DONORS_DATA = {
    "D-001": {"name": "Carlos Ruiz", "type": "O+", "status": "Ready", "last_donation": "2024-01-10"},
    "D-002": {"name": "Ana Smith", "type": "A-", "status": "In Waiting", "last_donation": "2023-11-05"}
}

# ============================================
# RF-01: TODO 2 - ENDPOINT RAÍZ
# ============================================
@app.get("/")
async def root() -> dict[str, str]:
    """Información básica de la API de Banco de Sangre."""
    return {
        "name": "Blood Bank API",
        "version": "1.0.0",
        "domain": "blood-bank"
    }

# ============================================
# RF-02: TODO 3 - PERSONALIZED WELCOME
# Ruta sugerida: GET /{actor}/{name}
# ============================================
@app.get("/donor/{name}")
async def welcome_donor(name: str, language: str = "es") -> dict[str, str]:
    """
    Bienvenida personalizada para el donante.
    Idiomas soportados: es, en, fr
    """
    greetings = {
        "es": f"¡Bienvenido al banco de sangre, {name}! Gracias por tu valor.",
        "en": f"Welcome to the blood bank, {name}! Thank you for your courage.",
        "fr": f"Bienvenue a la banque de sang, {name}! Merci pour votre courage."
    }
    # Si el idioma no está, usamos español por defecto
    message = greetings.get(language.lower(), greetings["es"])
    return {"message": message}

# ============================================
# RF-03: TODO 4 - ENTITY INFORMATION (DONORS)
# Ruta sugerida: GET /{entity}/{identifier}/info
# ============================================
@app.get("/donors/{identifier}/info")
async def get_donor_info(identifier: str, detail_level: str = "basic") -> dict:
    """
    Obtiene información detallada de un donante por su código (ID).
    Niveles de detalle: basic, full
    """
    donor = DONORS_DATA.get(identifier.upper())
    
    if not donor:
        raise HTTPException(status_code=404, detail="Donante no encontrado")

    if detail_level.lower() == "full":
        return {"id": identifier, **donor}
    
    # Nivel de detalle básico (solo nombre y tipo de sangre)
    return {
        "id": identifier,
        "name": donor["name"],
        "blood_type": donor["type"]
    }

# ============================================
# RF-04: TODO 5 - TIME-BASED SERVICE (SCHEDULE)
# Ruta sugerida: GET /service/schedule
# ============================================
@app.get("/service/schedule")
async def blood_bank_schedule(hour: int) -> dict:
    """
    Informa sobre los servicios disponibles según la hora (0-23).
    """
    if 6 <= hour <= 11:
        return {
            "shift": "Morning",
            "message": "Laboratorio activo para extracciones",
            "available": ["donations", "blood_tests"]
        }
    elif 12 <= hour <= 17:
        return {
            "shift": "Afternoon",
            "message": "Procesamiento de unidades y distribución",
            "available": ["inventory_check", "hospital_delivery"]
        }
    else:
        return {
            "shift": "Night",
            "message": "Solo emergencias y recepción de solicitudes urgentes",
            "available": ["emergency_requests"]
        }

# ============================================
# RF-05: TODO 6 - HEALTH CHECK
# ============================================
@app.get("/health")
async def health_check() -> dict[str, str]:
    """Estado de salud de la API."""
    return {
        "status": "healthy",
        "domain": "blood-bank"
    }