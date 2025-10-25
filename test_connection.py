#!/usr/bin/env python3
"""
Script para probar la conexión a la base de datos
"""

import os
import psycopg2
from dotenv import load_dotenv
import logging

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_connection():
    """Prueba diferentes formas de conectar a la base de datos"""
    
    print("🔍 DIAGNÓSTICO DE CONEXIÓN A BASE DE DATOS")
    print("=" * 50)
    
    # Mostrar variable de entorno BD_STRING
    print("\n📋 Variable de entorno BD_STRING:")
    bd_string = os.getenv('BD_STRING')
    if bd_string:
        # Ocultar contraseña por seguridad
        if '://' in bd_string:
            parts = bd_string.split('://')
            if len(parts) == 2:
                protocol = parts[0]
                rest = parts[1]
                if '@' in rest:
                    user_pass, host_db = rest.split('@', 1)
                    if ':' in user_pass:
                        user, password = user_pass.split(':', 1)
                        safe_password = '*' * len(password)
                        safe_rest = f"{user}:{safe_password}@{host_db}"
                        display_value = f"{protocol}://{safe_rest}"
                    else:
                        display_value = bd_string
                else:
                    display_value = bd_string
            else:
                display_value = bd_string
        else:
            display_value = bd_string
        print(f"  ✅ BD_STRING: {display_value}")
    else:
        print(f"  ❌ BD_STRING: No definida")
    
    print("\n🔧 Intentando conexión con BD_STRING...")
    
    # Probar con BD_STRING
    bd_string = os.getenv('BD_STRING')
    if not bd_string:
        print("   ❌ BD_STRING no está definida")
        return False
    
    print("\n1️⃣ Probando con BD_STRING...")
    try:
        conn = psycopg2.connect(bd_string)
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        print(f"   ✅ Conexión exitosa!")
        print(f"   📊 PostgreSQL version: {version[0]}")
        
        # Probar si la base de datos rifa_db existe
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'rifa_db';")
        if cursor.fetchone():
            print(f"   ✅ Base de datos 'rifa_db' existe")
        else:
            print(f"   ⚠️  Base de datos 'rifa_db' no existe")
        
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def show_help():
    """Muestra ayuda para configurar la conexión"""
    print("\n🆘 AYUDA PARA CONFIGURAR LA CONEXIÓN")
    print("=" * 50)
    print("\n📝 Configuración requerida:")
    print("\n1️⃣ Variable BD_STRING:")
    print("   BD_STRING=postgresql://usuario:contraseña@host:puerto/nombre_bd")
    print("   Ejemplo: BD_STRING=postgresql://postgres:123456@localhost:5432/rifa_db")
    
    print("\n2️⃣ Crear archivo .env:")
    print("   Crea un archivo .env en la raíz del proyecto con:")
    print("   BD_STRING=tu_string_de_conexion_completo")
    
    print("\n🔧 Comandos útiles:")
    print("   - Verificar PostgreSQL: pg_ctl status")
    print("   - Conectar manualmente: psql 'tu_string_de_conexion'")
    print("   - Crear base de datos: createdb rifa_db")
    
    print("\n💡 Formato del string de conexión:")
    print("   postgresql://[usuario]:[contraseña]@[host]:[puerto]/[base_de_datos]")
    print("   Ejemplo: postgresql://postgres:mipassword@localhost:5432/rifa_db")

if __name__ == "__main__":
    success = test_connection()
    if not success:
        show_help()
