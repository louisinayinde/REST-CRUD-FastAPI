# 🚀 FastAPI CRUD REST API

Un projet REST API moderne construit avec FastAPI, SQLModel et SQLite pour la gestion de livres et d'utilisateurs.

## 📋 Fonctionnalités

- ✅ **CRUD complet** pour Books et Users
- ✅ **Validation Pydantic** avec typage statique
- ✅ **API Documentation** automatique (OpenAPI/Swagger)
- ✅ **Architecture modulaire** et scalable
- ✅ **Gestion d'erreurs** robuste
- ✅ **Logging structuré** avec corrélation d'ID
- ✅ **Configuration** via variables d'environnement
- ✅ **Docker** ready
- ✅ **Tests** unitaires et d'intégration

## 🏗️ Architecture

```
app/
├── api/           # Routes et endpoints FastAPI
├── core/          # Configuration, exceptions, logging
├── db/            # Configuration base de données
├── models/        # Modèles SQLModel (persistence)
├── schemas/       # Schémas Pydantic (validation API)
└── services/      # Logique métier
```

## 🚀 Installation et Démarrage

### 1. Cloner et installer les dépendances

```bash
git clone <repo-url>
cd REST-CRUD-FastAPI
pip install -r requirements.txt
```

### 2. Configuration

```bash
cp env.example .env
# Éditer .env selon vos besoins
```

### 3. Initialiser la base de données

```bash
python scripts/init_db.py
```

### 4. Lancer l'application

```bash
# Mode développement
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Ou avec Docker
docker-compose up --build
```

### 5. Accéder à la documentation

- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

## 📚 API Endpoints

### Books
- `GET /api/v1/books` - Lister tous les livres
- `GET /api/v1/books/{id}` - Récupérer un livre
- `POST /api/v1/books` - Créer un livre
- `PUT /api/v1/books/{id}` - Mettre à jour un livre
- `DELETE /api/v1/books/{id}` - Supprimer un livre

### Users
- `GET /api/v1/users` - Lister tous les utilisateurs
- `GET /api/v1/users/{id}` - Récupérer un utilisateur
- `POST /api/v1/users` - Créer un utilisateur
- `PUT /api/v1/users/{id}` - Mettre à jour un utilisateur
- `DELETE /api/v1/users/{id}` - Supprimer un utilisateur

## 🧪 Tests

```bash
# Tous les tests
pytest

# Tests unitaires seulement
pytest tests/unit/

# Tests d'intégration
pytest tests/integration/

# Avec coverage
pytest --cov=app tests/
```

## 🔧 Développement

### Formatage du code

```bash
# Formatter avec Black
black app/ tests/

# Trier les imports avec isort
isort app/ tests/

# Vérifier avec flake8
flake8 app/ tests/

# Vérification de types avec mypy
mypy app/
```

### Base de données

```bash
# Créer une migration
alembic revision --autogenerate -m "Description"

# Appliquer les migrations
alembic upgrade head

# Revenir en arrière
alembic downgrade -1
```

## 🐳 Docker

```bash
# Build et run
docker-compose up --build

# En mode détaché
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

## 📊 Monitoring

- **Health Check** : `GET /health`
- **Metrics** : `GET /metrics` (Prometheus format)
- **Logs** : Structured JSON logging

## 🔒 Sécurité

- Validation stricte des entrées
- Headers de sécurité HTTP
- CORS configuré
- Rate limiting (à implémenter)
- Authentification JWT (futur)

## 🚀 Déploiement

### Production

1. Configurer les variables d'environnement
2. Utiliser PostgreSQL au lieu de SQLite
3. Configurer HTTPS
4. Mettre en place un reverse proxy (Nginx)
5. Monitoring et alerting

## 📝 Licence

MIT License - voir [LICENSE](LICENSE) pour plus de détails.

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📞 Support

Pour toute question ou problème, ouvrez une issue sur GitHub.

