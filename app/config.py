# Demo configuration -- intentionally insecure for the ACR audit demo.
SECRET_KEY = "dev-secret-please-change"
JWT_SECRET = "acr-demo-jwt-secret-123"
DATABASE_URL = "postgresql://admin:SuperSecret123@db.internal:5432/shop"
DEBUG = True
