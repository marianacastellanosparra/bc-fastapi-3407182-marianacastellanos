🩸 Blood Bank Management API

¡Bienvenido a la API de Gestión del Banco de Sangre! Este proyecto fue desarrollado como parte de la Semana 01 del Bootcamp FastAPI Zero to Hero. Se trata de una solución profesional diseñada para gestionar donantes, verificar horarios de servicio y procesar solicitudes de hemoderivados.

🏛️ Dominio Asignado
Dominio: Banco de Sangre

Entidades: Donantes (Donors), Donaciones (Donations), Tipos de Sangre (Blood Types), Solicitudes (Requests).

🚀 Características y Requisitos Funcionales
La API cumple con los siguientes requisitos integradores:

1. Información de la API (RF-01)
Ruta: GET /

Descripción: Retorna la metadata básica del sistema, versión y el dominio asignado.

2. Bienvenida Personalizada (RF-02)
Ruta: GET /donor/{name}

Descripción: Saluda cordialmente al donante que interactúa con el sistema.

Parámetros: * name (Path): Nombre del donante.

language (Query): Soporta español (es), inglés (en) y francés (fr).

3. Información de Donantes (RF-03)
Ruta: GET /donors/{identifier}/info

Descripción: Consulta los datos de un donante específico mediante su código único.

Parámetros:

identifier (Path): Código del donante (Ej: D-001).

detail_level (Query): basic (nombre y tipo) o full (incluye estado y fecha de última donación).

4. Gestión de Horarios de Servicio (RF-04)
Ruta: GET /service/schedule

Descripción: Informa qué servicios del banco de sangre están activos según la hora proporcionada.

Lógica:

06:00 - 11:00: Turno Mañana (Extracciones).

12:00 - 17:00: Turno Tarde (Distribución y Laboratorio).

18:00 - 05:00: Turno Noche (Emergencias).

5. Monitoreo de Salud (RF-05)
Ruta: GET /health

Descripción: Verifica que el servicio esté operativo.

🛠️ Tecnologías Utilizadas
Python 3.10+

FastAPI: Framework principal.

Uvicorn: Servidor ASGI.

Type Hints: Tipado fuerte para mayor robustez.

Asincronía: Implementación de endpoints con async def.

🏃 Ejecución Local
Clonar el repositorio:

Bash
git clone [URL-DE-TU-REPOSITORIO]
cd 3-project/starter
Instalar dependencias:

Bash
pip install fastapi uvicorn
Iniciar la API:

Bash
uvicorn src.main:app --reload
Acceder a la documentación:
Abre tu navegador en http://127.0.0.1:8000/docs para probar todos los endpoints de forma interactiva.

🧪 Ejemplos de Pruebas (Curl)
Consulta de Donante (Nivel Full):

Bash
curl "http://127.0.0.1:8000/donors/D-001/info?detail_level=full"
Verificar Horario (Turno Noche):

Bash
curl "http://127.0.0.1:8000/service/schedule?hour=22"
Desarrollado por: Mariana Castellanos - Bootcamp FastAPI 2026.