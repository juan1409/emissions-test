# Quickstart

## 1) Backend (Django + DRF)
```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver 0.0.0.0:8000
```
Prueba en el navegador: <http://localhost:8000/api/emissions/>

## 2) Frontend (Angular)
Crea el proyecto Angular dentro de `frontend/` y **pega los snippets**.

```bash
cd ../frontend
ng new emissions-app --routing=false --style=css
cd emissions-app
npm i chart.js ng2-charts
```

Copia los archivos de `frontend/snippets/src/app/` a `emissions-app/src/app/` y:
- Declara `EmissionsComponent` en `AppModule` (o usa standalone si prefieres).
- Inserta `<app-emissions></app-emissions>` en `src/app/app.component.html`.
- Importa `HttpClientModule` y `FormsModule` en `AppModule` si no usas standalone.

Corre el frontend:
```bash
npm start
# o: ng serve --open
```

## 3) Bonus (Docker)
```bash
docker compose up --build
```
