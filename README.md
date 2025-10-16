# Anthesis Tech Test — Base Estructura (VS Code)


🌍 Emissions App — Technical Test (Colombia)

Full-stack web application to visualize annual CO₂ emissions.
The backend is built with Django REST Framework, and the frontend with Angular 17 + Chart.js (ng2-charts).
Includes unit testing, endpoint documentation, and Docker configuration for easy deployment.

🧩 Project Structure
pt/
├── backend/
│   ├── emissions/                # Main app (views, serializers, tests)
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── emissions_api/            # Django project configuration
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── db.sqlite3
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   └── emissions-app/
│       ├── src/
│       │   └── app/
│       │       ├── app.ts
│       │       ├── app.html
│       │       ├── emissions.component.ts
│       │       ├── emissions.component.html
│       │       ├── emissions.service.ts
│       │       └── emissions.types.ts
│       ├── angular.json
│       ├── package.json
│       └── tsconfig.app.json
│
├── docker-compose.yml
├── Dockerfile.backend
├── Dockerfile.frontend
└── README.md

⚙️ Backend (Django REST Framework)
Installation and Setup
cd backend
python -m venv .venv
source .venv/bin/activate       # Linux / Mac
.venv\Scripts\activate          # Windows

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

Available Endpoint
Method	Endpoint	Description
GET	/api/emissions/	Returns a list of emissions per year
Example Response
[
  { "year": 2015, "emissions": 5.2 },
  { "year": 2016, "emissions": 2.9 },
  { "year": 2017, "emissions": 5.0 },
  { "year": 2018, "emissions": 3.1 },
  { "year": 2019, "emissions": 5.7 }
]

Unit Test

To validate the API behavior, run:

python manage.py test emissions -v 2


Expected output:

test_get_emissions_ok ... ok
----------------------------------------------------------------------
Ran 1 test in 0.014s
OK

💻 Frontend (Angular + Chart.js)
Installation and Run
cd frontend/emissions-app
npm install
npm start


Frontend will be available at http://localhost:4200

The EmissionsComponent:

Fetches emissions data from the Django backend.

Displays the data as a responsive line chart with gradient styling.

Handles API errors gracefully with visual feedback.

🧠 Frontend Key Files
File	Purpose
emissions.service.ts	Fetches data from backend API
emissions.component.ts	Handles logic and chart rendering
emissions.component.html	Displays the chart
emissions.types.ts	Defines the Emission TypeScript interface
🐳 Deployment with Docker
Start the full stack (backend + frontend)
docker-compose up --build


This will launch two containers:

Backend: available at http://localhost:8000

Frontend: available at http://localhost:4200

🧾 Dockerfile.backend
FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

🧾 Dockerfile.frontend
FROM node:20
WORKDIR /app
COPY frontend/emissions-app/package*.json ./
RUN npm install
COPY frontend/emissions-app/ .
EXPOSE 4200
CMD ["npm", "start"]

🧩 docker-compose.yml
version: "3.9"
services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    ports:
      - "8000:8000"

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    ports:
      - "4200:4200"
    depends_on:
      - backend

📦 Backend Dependencies (backend/requirements.txt)
Django>=5.0,<6.0
djangorestframework>=3.14
django-cors-headers>=4.3
pytest>=8.0
pytest-django>=4.8
gunicorn>=21.2

🧰 Tech Stack
Layer	Technology
Backend	Django 5, Django REST Framework
Frontend	Angular 17, Chart.js, ng2-charts
Database	SQLite (development mode)
Testing	unittest (Python built-in)
Containers	Docker, Docker Compose
✅ How to Review or Run the Test

Clone the repository.

Run the backend with:

python manage.py runserver


Start the frontend with:

npm start


Open http://localhost:4200
 to view the chart.

Run the unit tests:

python manage.py test emissions -v 2


(Optional) Run everything via Docker:

docker-compose up --build

✍️ Author

Developed by Juan David Sierra Ocampo
Technical Test — Colombia (Full Stack Developer Challenge)