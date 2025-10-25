#!/usr/bin/env python3
"""
Script para iniciar el servidor Flask de la aplicación de rifas
"""

import os
import sys
from app import app

def main():
    print("🚀 Iniciando servidor Flask...")
    print("📊 Aplicación: Gana con el Ingeniero")
    print("🌐 URL: http://127.0.0.1:5000")
    print("📱 Admin: http://127.0.0.1:5000/admin")
    print("=" * 50)
    
    try:
        # Verificar que las variables de entorno estén configuradas
        if not os.getenv('BD_STRING'):
            print("⚠️  ADVERTENCIA: Variable BD_STRING no está definida")
            print("   El sistema funcionará pero sin base de datos")
            print("   Configura tu archivo .env con BD_STRING")
            print()
        
        # Iniciar servidor
        app.run(
            debug=True,
            host='0.0.0.0',
            port=5000,
            use_reloader=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Servidor detenido por el usuario")
    except Exception as e:
        print(f"❌ Error iniciando servidor: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
