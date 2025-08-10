poetry add fastapi uvicorn tortoise-orm asyncpg python-dotenv redis "passlib[bcrypt]" python-jose

backend/
│── app/
│   │── __init__.py
│   │── main.py
│   │── config.py
│   │── models.py
│   │── auth.py
│   │── routes/
│   │   │── __init__.py
│   │   │── user_routes.py
│   │   │── project_routes.py
│   │   │── task_routes.py
│   │── utils/
│       │── __init__.py
│       │── jwt_handler.py
│       │── redis_handler.py
│
│── requirements.txt
│── .env

give all files for this folder structure give each code or at least give code structures