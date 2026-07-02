#!/usr/bin/env python3
import sys
from app.core.database import init_db
from app.core.config import settings

def main():
    print("🚀 Inicializando base de datos...")
    print(f"📌 Conectando a: {settings.DATABASE_URL}")
    
    try:
        init_db()
        print("✅ Base de datos inicializada exitosamente!")
        print("📋 Tablas creadas:")
        print("   - users")
        print("   - refresh_tokens")
        return 0
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
