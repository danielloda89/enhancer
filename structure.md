cv_enhancement_platform/
├── .env                      # Environment variables
├── .gitignore
├── alembic/                  # Database migrations
│   ├── versions/
│   └── alembic.ini
├── docker-compose.yml        # Local development with PostgreSQL
├── Dockerfile
├── pyproject.toml            # Modern dependency management
├── README.md
│
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI app initialization
│   │
│   ├── core/                  # Cross-cutting concerns
│   │   ├── __init__.py
│   │   ├── config.py          # Pydantic settings
│   │   ├── security.py        # Auth, passwords, JWT
│   │   ├── database.py        # SQLAlchemy setup
│   │   └── exceptions.py      # Global exception handlers
│   │
│   ├── domain/                 # Business logic layer
│   │   ├── __init__.py
│   │   ├── user/              # User bounded context
│   │   │   ├── __init__.py
│   │   │   ├── models.py       # Domain models (Pydantic)
│   │   │   ├── service.py      # Business logic
│   │   │   └── interfaces.py   # Abstract repositories
│   │   └── cv/                 # CV bounded context
│   │       ├── __init__.py
│   │       ├── models.py
│   │       ├── service.py
│   │       └── interfaces.py
│   │
│   ├── infrastructure/         # External concerns
│   │   ├── __init__.py
│   │   ├── database/          
│   │   │   ├── __init__.py
│   │   │   ├── models.py       # SQLAlchemy ORM models
│   │   │   └── repositories/   # Implementations of domain interfaces
│   │   │       ├── user_repository.py
│   │   │       └── cv_repository.py
│   │   └── ai/                 # AI integration
│   │       ├── __init__.py
│   │       ├── client.py       # LangChain setup
│   │       └── prompts.py
│   │
│   ├── api/                     # Presentation layer
│   │   ├── __init__.py
│   │   ├── dependencies/        # FastAPI dependencies
│   │   │   ├── __init__.py
│   │   │   ├── auth.py          # get_current_user, etc
│   │   │   └── database.py      # get_db session
│   │   │
│   │   └── routes/              # Route handlers
│   │       ├── __init__.py
│   │       ├── v1/              # API versioning
│   │       │   ├── __init__.py
│   │       │   ├── auth.py
│   │       │   ├── users.py
│   │       │   └── cvs.py
│   │
│   ├── schemas/                  # Pydantic models for API
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── cv.py
│   │   └── auth.py
│   │
│   └── utils/                    # Helper functions
│       ├── __init__.py
│       ├── file_handler.py
│       └── validators.py
│
└── tests/                         # pytest structure
    ├── __init__.py
    ├── conftest.py                 # Fixtures
    ├── unit/
    │   ├── test_user_service.py
    │   └── test_security.py
    └── integration/
        ├── test_auth_api.py
        └── test_cv_api.py