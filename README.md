# Real Club de Regatas Galicia — Proyecto Python/Flask

Aplicación web completa generada a partir del snapshot de la app RCRG.

## Requisitos

- Python 3.10+
- pip

## Instalación rápida

```bash
# 1. Clonar / descomprimir el proyecto
cd rcrg-python

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
# venv\Scripts\activate       # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Edita .env si es necesario

# 5. Ejecutar (crea la BD y siembra datos automáticamente)
python app.py
```

Abre http://localhost:5000 en tu navegador.

## Acceso al panel de administración

- URL: http://localhost:5000/admin
- Email: admin@rcrgalicia.com
- Contraseña: rcrg2024admin

⚠️ **Cambia la contraseña en producción.**

## Estructura del proyecto

```
rcrg-python/
├── app.py                  # Aplicación Flask principal
├── seed_data.py            # Datos iniciales (regatas, noticias, galería, etc.)
├── requirements.txt
├── .env.example
├── README.md
├── templates/
│   ├── base.html           # Plantilla base
│   ├── index.html          # Página principal
│   ├── login.html          # Login admin
│   └── admin/
│       ├── dashboard.html  # Panel admin
│       ├── regattas.html
│       ├── news.html
│       ├── gallery.html
│       ├── messages.html
│       ├── sponsors.html
│       └── content.html
└── static/
    ├── css/styles.css
    ├── js/main.js
    └── img/                # Imágenes locales (ver /ExportVersion > images/)
```

## API REST incluida

| Endpoint          | Descripción              |
|-------------------|--------------------------|
| GET /api/regattas | Lista de regatas activas |
| GET /api/news     | Noticias publicadas      |
| GET /api/gallery  | Imágenes de la galería   |

Ejemplo: `GET /api/regattas?year=2026`

## Despliegue en producción

```bash
# Con gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# Variables de entorno recomendadas
SECRET_KEY=<clave-aleatoria-larga>
DATABASE_URL=postgresql://user:pass@host/rcrg
FLASK_ENV=production
```
