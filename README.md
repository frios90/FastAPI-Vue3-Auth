# FastAPI Vue3 Auth - Base para autenticacion JWT con Refresh Token Rotation

Una base solida y moderna para proyectos que requieren autenticacion segura con JWT.

---

## Caracteristicas Principales

- Autenticacion JWT con Access Token (10 min) y Refresh Token (8 horas)
- Refresh Token Rotation automatica por seguridad
- Refresh Token en cookie HttpOnly (inaccesible desde JavaScript)
- Proteccion contra CSRF con SameSite=Lax
- Logout seguro que revoca el Refresh Token en BD
- Restauracion automatica de sesion al recargar (F5)
- Interceptor Axios con refresh automatico en 401
- Tema oscuro/claro con persistencia en localStorage
- Dashboard moderno con Vuetify 3 (parallax, carrusel, estadisticas)
- Documentacion integrada en la vista About
- Codigo limpio y estructurado listo para produccion

---

## Stack Tecnologico

Backend: FastAPI + SQLAlchemy + PostgreSQL
Frontend: Vue 3 + Vite + Pinia
UI: Vuetify 3 + Material Design Icons
Autenticacion: JWT + Refresh Token Rotation
HTTP Client: Axios + Interceptores
Base de Datos: PostgreSQL

---

## Estructura del Proyecto

fastapi-vue3-auth/
├── backend/
│   ├── app/
│   │   ├── api/         # Endpoints (auth, users)
│   │   ├── core/        # Configuracion, seguridad, BD
│   │   ├── models/      # Modelos SQLAlchemy
│   │   ├── schemas/     # Schemas Pydantic
│   │   └── crud/        # Operaciones BD
│   ├── .env             # Variables de entorno
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── api/         # Cliente Axios
    │   ├── stores/      # Pinia (auth, theme)
    │   ├── views/       # Login, Register, Dashboard, About, Services
    │   ├── components/  # Navbar compartido
    │   └── composables/ # useTheme
    ├── .env
    └── package.json

---

## Configuracion Rapida

### 1. Backend

cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env      # Configurar DATABASE_URL
python init_db.py         # Crear tablas
uvicorn app.main:app --reload --port 8100

### 2. Frontend

cd frontend
npm install
cp .env.example .env      # Configurar VITE_API_URL
npm run dev

### 3. Variables de Entorno

Backend (.env)

DATABASE_URL=postgresql://user:pass@localhost:5432/db
SECRET_KEY=tu_clave_secreta
ACCESS_TOKEN_EXPIRE_MINUTES=10
REFRESH_TOKEN_EXPIRE_HOURS=8

Frontend (.env)

VITE_API_URL=http://localhost:8100

---

## Flujo de Autenticacion

Login → Access Token (memoria) + Refresh Token (cookie HttpOnly)

Cada peticion → Authorization: Bearer {Access Token}

Access Token expira (10 min) → 401 → /auth/refresh (usa cookie)

Nuevo Access Token → Reintentar peticion original

Logout → Revocar Refresh Token en BD → Eliminar cookie

---

## Endpoints API

POST   /auth/register    Registrar usuario
POST   /auth/login       Iniciar sesion
POST   /auth/refresh     Renovar Access Token
POST   /auth/logout      Cerrar sesion
GET    /auth/me          Obtener usuario actual
GET    /auth/check       Verificar sesion activa

---

## Vistas

Login: Formulario de autenticacion
Register: Registro de nuevos usuarios
Dashboard: Panel con estadisticas, carrusel y perfil
About: Documentacion tecnica del proyecto
Services: Lista de servicios disponibles

---

## Seguridad

- Access Token en memoria (no persistente)
- Refresh Token en cookie HttpOnly (protegido contra XSS)
- Refresh Token Rotation en cada uso
- Revocacion de tokens en logout
- CORS configurado para dominios especificos
- Validacion de entrada con Pydantic
- Contrasenas hasheadas con bcrypt/pbkdf2

---

## Requisitos

- Python 3.10 o superior
- Node.js 18 o superior
- PostgreSQL 14 o superior

---

## Licencia

MIT

---

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request.

---

Desarrollado por FRAN
