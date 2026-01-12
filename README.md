# MiniShop API

API REST desarrollada con FastAPI para gestionar un mini e-commerce. Proyecto en desarrollo que incluye gestión de usuarios y productos.

## 🛠️ Stack Tecnológico

- **Framework**: FastAPI 0.124.4
- **Base de Datos**: PostgreSQL
- **ORM**: SQLAlchemy 2.0.45
- **Migraciones**: Alembic 1.17.2
- **Validación**: Pydantic 2.12.5
- **Servidor ASGI**: Uvicorn 0.38.0

## 📁 Estructura del Proyecto

```
minishop-api/
├── alembic/              # Configuración y migraciones de Alembic
│   ├── versions/         # Archivos de migración
│   └── env.py            # Configuración del entorno de Alembic
├── app/
│   ├── __init__.py
│   ├── main.py           # Aplicación principal FastAPI
│   ├── db.py             # Configuración de la base de datos
│   ├── models.py         # Modelos SQLAlchemy (User, Product)
│   ├── schemas.py        # Esquemas Pydantic para validación
│   └── routes/           # Endpoints de la API (vacío por ahora)
├── alembic.ini           # Configuración de Alembic
├── requirements.txt      # Dependencias del proyecto
└── README.md            # Este archivo
```

## 🚀 Configuración del Proyecto

### Prerrequisitos

- Python 3.12+
- PostgreSQL 12+
- pip (gestor de paquetes de Python)

### Instalación

1. **Clonar el repositorio** (si aplica):
   ```bash
   git clone <url-del-repositorio>
   cd minishop-api
   ```

2. **Crear un entorno virtual**:
   ```bash
   python3 -m venv venv
   ```

3. **Activar el entorno virtual**:
   ```bash
   # En Linux/Mac:
   source venv/bin/activate
   
   # En Windows:
   venv\Scripts\activate
   ```

4. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

### Configuración de la Base de Datos

1. **Crear la base de datos PostgreSQL**:
   ```sql
   CREATE DATABASE practice;
   ```

2. **Configurar la conexión**:
   
   Actualmente la URL de conexión está hardcodeada en `app/db.py`. Deberías configurarla según tu entorno:
   
   ```python
   DATABASE_URL = "postgresql+psycopg2://usuario:contraseña@localhost:5433/practice"
   ```
   
   **Nota**: Se recomienda usar variables de entorno para mayor seguridad. Puedes crear un archivo `.env` y usar `python-dotenv` para cargarlo.

## 🗄️ Migraciones de Base de Datos

El proyecto utiliza Alembic para gestionar las migraciones de la base de datos.

### Ejecutar migraciones

1. **Aplicar todas las migraciones pendientes**:
   ```bash
   alembic upgrade head
   ```

2. **Crear una nueva migración** (después de modificar los modelos):
   ```bash
   alembic revision --autogenerate -m "descripción de la migración"
   ```

3. **Ver el estado de las migraciones**:
   ```bash
   alembic current
   alembic history
   ```

4. **Revertir la última migración**:
   ```bash
   alembic downgrade -1
   ```

### Migraciones Existentes

- **77a4c896a9ef_initial_migration**: Migración inicial que crea las tablas `users` y `products`

## ▶️ Ejecutar el Proyecto

### Modo Desarrollo

Para ejecutar el servidor en modo desarrollo con recarga automática:

```bash
uvicorn app.main:app --reload
```

El servidor estará disponible en: `http://localhost:8000`

### Modo Producción

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Documentación Interactiva

FastAPI genera automáticamente documentación interactiva:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 📡 Endpoints Disponibles

### Health Check

- **GET** `/health`
  - Verifica el estado de la API
  - Respuesta: `{"status": "okiwikiditi"}`

### Usuarios

- **GET** `/users`
  - Lista todos los usuarios
  - Respuesta: Lista de usuarios (sin contraseña)
  - Response Model: `List[UserRead]`

- **POST** `/users`
  - Crea un nuevo usuario
  - Body:
    ```json
    {
      "email": "usuario@example.com",
      "password": "contraseña123"
    }
    ```
  - Respuesta: Usuario creado (sin contraseña)
  - Response Model: `UserRead`

## 📊 Modelos de Datos

### User

- `id` (int): Identificador único, clave primaria
- `email` (string): Email único del usuario
- `password` (string): Contraseña del usuario

### Product

- `id` (int): Identificador único, clave primaria
- `name` (string): Nombre del producto
- `price` (int): Precio en centavos (para evitar problemas con floats)

## 🔒 Seguridad y Mejoras Futuras

### Recomendaciones

1. **Variables de Entorno**: Mover las credenciales de la base de datos a variables de entorno usando un archivo `.env`
2. **Hashing de Contraseñas**: Implementar hash de contraseñas (bcrypt, argon2) antes de almacenarlas
3. **Autenticación**: Agregar JWT o OAuth2 para autenticación de usuarios
4. **Validación**: Mejorar validación de emails y contraseñas en los schemas
5. **Endpoints de Productos**: Implementar CRUD completo para productos
6. **Manejo de Errores**: Agregar manejo de errores personalizado y códigos de estado HTTP apropiados
7. **Testing**: Agregar tests unitarios y de integración
8. **Logging**: Implementar sistema de logging estructurado

## 📝 Notas de Desarrollo

- El endpoint de health check tiene un mensaje personalizado: "okiwikiditi"
- Las contraseñas se almacenan en texto plano (se recomienda implementar hashing)
- El modelo `Product` está definido pero aún no tiene endpoints implementados
- La carpeta `app/routes/` está preparada para organizar los endpoints en módulos separados

## 🤝 Contribuir

Este es un proyecto personal en desarrollo. Las contribuciones y sugerencias son bienvenidas.

## 📄 Licencia

[Especificar licencia si aplica]
