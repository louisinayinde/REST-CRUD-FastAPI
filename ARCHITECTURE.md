# 🏗️ Architecture & Design - REST CRUD FastAPI

## 📊 Diagramme Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                            │
├─────────────────────────────────────────────────────────────────┤
│  Frontend/Postman/curl → HTTP/HTTPS → Load Balancer (future)   │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                     API GATEWAY LAYER                          │
├─────────────────────────────────────────────────────────────────┤
│  • Rate Limiting     • CORS     • Request Validation           │
│  • Authentication    • Logging  • Response Transformation      │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                   APPLICATION LAYER                            │
├─────────────────────────────────────────────────────────────────┤
│  FastAPI Application                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │   Routes    │  │ Middleware  │  │  Exception  │             │
│  │  /books     │  │  Logging    │  │  Handlers   │             │
│  │  /users     │  │  CORS       │  │  Validation │             │
│  └─────────────┘  └─────────────┘  └─────────────┘             │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                    BUSINESS LAYER                              │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │   Service   │  │    DTO      │  │ Validation  │             │
│  │   Layer     │  │  Models     │  │   Layer     │             │
│  │             │  │             │  │ (Pydantic)  │             │
│  └─────────────┘  └─────────────┘  └─────────────┘             │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                    DATA LAYER                                  │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │    ORM      │  │  Database   │  │ Migration   │             │
│  │ (SQLModel)  │  │   SQLite    │  │   System    │             │
│  │             │  │             │  │             │             │
│  └─────────────┘  └─────────────┘  └─────────────┘             │
└─────────────────────────────────────────────────────────────────┘
```

## 🎯 Modèle de Données

### Entités Principales

#### 📚 Books
```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    isbn VARCHAR(20) UNIQUE,
    publication_year INTEGER CHECK (publication_year > 0),
    genre VARCHAR(100),
    pages INTEGER CHECK (pages > 0),
    language VARCHAR(10) DEFAULT 'en',
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 👤 Users
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    full_name VARCHAR(255) NOT NULL,
    age INTEGER CHECK (age >= 0 AND age <= 150),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Relations et Index
- **Index uniques** : `books.isbn`, `users.username`, `users.email`
- **Index de performance** : `books.author`, `books.genre`, `users.is_active`
- **Contraintes** : Validation des années, âges, emails

## 🔧 Choix Techniques & Trade-offs

### 1. **FastAPI** vs Flask/Django
✅ **Choix** : FastAPI
- **Avantages** : Typage statique, validation automatique, OpenAPI intégré, async/await
- **Trade-off** : Courbe d'apprentissage vs Flask, écosystème plus jeune vs Django

### 2. **SQLModel** vs SQLAlchemy Core
✅ **Choix** : SQLModel
- **Avantages** : Typage natif, intégration Pydantic, moins de boilerplate
- **Trade-off** : Plus récent vs SQLAlchemy mature

### 3. **SQLite** vs PostgreSQL
✅ **Choix** : SQLite (dev) + PostgreSQL (prod future)
- **Avantages** : Simplicité, zéro config, parfait pour prototype
- **Trade-off** : Limitations concurrentielles vs PostgreSQL

### 4. **Architecture DTO vs Modèles de Persistence**
✅ **Choix** : Séparation claire
```python
# DTO (API Layer)
class BookCreate(BaseModel):
    title: str
    author: str
    isbn: Optional[str] = None

# Persistence Model (Database Layer)
class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    author: str
    # ... autres champs
```

## 🛡️ Stratégies de Gestion d'Erreurs

### 1. **Gestion d'Erreurs HTTP**
```python
# Erreurs personnalisées
class BookNotFoundError(HTTPException):
    def __init__(self, book_id: int):
        super().__init__(
            status_code=404,
            detail=f"Book with ID {book_id} not found"
        )
```

### 2. **Idempotence**
- **PUT** : Idempotent par design
- **POST** : Validation des doublons (ISBN unique)
- **DELETE** : Idempotent (404 si déjà supprimé)

### 3. **Retries & Timeouts**
```python
# Configuration des timeouts
TIMEOUT_SETTINGS = {
    "database": 5.0,
    "external_api": 10.0,
    "request": 30.0
}
```

### 4. **Rate Limiting**
```python
# Middleware de rate limiting
@limiter.limit("10/minute")
async def create_book(request: Request):
    # ...
```

## 📊 Observabilité

### 1. **Logging Structuré**
```python
import structlog

logger = structlog.get_logger()

# Log avec contexte
logger.info("book_created", 
    book_id=book.id, 
    title=book.title,
    user_id=current_user.id
)
```

### 2. **Métriques**
- **Counter** : `books_created_total`, `users_registered_total`
- **Histogram** : `request_duration_seconds`
- **Gauge** : `active_connections`

### 3. **Traces & Corrélation**
```python
# Correlation ID dans chaque requête
@app.middleware("http")
async def add_correlation_id(request: Request, call_next):
    correlation_id = str(uuid.uuid4())
    request.state.correlation_id = correlation_id
    # ...
```

## 🔒 Sécurité

### 1. **Validation des Entrées**
- **Pydantic** : Validation automatique des types et contraintes
- **Sanitisation** : Nettoyage des inputs utilisateur
- **Limitation de taille** : Max 1MB par requête

### 2. **Headers HTTP Sécurisés**
```python
# Security headers
@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

### 3. **CORS Configuration**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

## 📈 Performance & Scalabilité

### 1. **Budget de Performance**
- **Latence** : < 100ms pour les opérations CRUD simples
- **Débit** : 1000 req/s sur une instance
- **Mémoire** : < 512MB par instance

### 2. **Optimisations**
- **Pagination** : LIMIT/OFFSET avec curseur pour les grandes datasets
- **Cache** : Redis pour les requêtes fréquentes (futur)
- **Connection Pooling** : Pool de connexions DB

### 3. **Monitoring**
- **Health Checks** : `/health`, `/ready`
- **Métriques Prometheus** : `/metrics`
- **Profiling** : PySpy pour l'analyse de performance

## 🚀 Roadmap Technique

### Phase 1 : MVP (Actuelle)
- CRUD basique Books/Users
- Validation Pydantic
- SQLite + SQLModel
- Docker

### Phase 2 : Production Ready
- PostgreSQL
- Authentication (JWT)
- Rate Limiting
- Monitoring complet

### Phase 3 : Scalabilité
- Redis Cache
- Load Balancer
- Microservices
- CI/CD Pipeline

