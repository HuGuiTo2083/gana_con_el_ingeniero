#!/usr/bin/env python3
"""
Script para probar el endpoint de aprobar/rechazar compras
"""

import requests
import json

def test_approve_compra():
    """Prueba el endpoint de aprobar compra"""
    
    # URL del endpoint
    url = "http://127.0.0.1:5000/api/admin/compra/test-id/estado"
    
    # Datos de prueba
    data = {
        "estado": "aprobada",
        "comentarios": "Prueba de aprobación"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    print("🧪 Probando endpoint de aprobar compra...")
    print(f"URL: {url}")
    print(f"Datos: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data, headers=headers)
        
        print(f"\n📊 Respuesta:")
        print(f"Status Code: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        
        try:
            response_data = response.json()
            print(f"JSON Response: {json.dumps(response_data, indent=2)}")
        except:
            print(f"Text Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("   Asegúrate de que Flask esté corriendo en http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_dashboard():
    """Prueba el endpoint del dashboard"""
    
    url = "http://127.0.0.1:5000/api/admin/dashboard"
    
    print("\n🧪 Probando endpoint del dashboard...")
    print(f"URL: {url}")
    
    try:
        response = requests.get(url)
        
        print(f"\n📊 Respuesta:")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Success: {data.get('success')}")
            if data.get('success'):
                stats = data.get('stats', {})
                print(f"Total compras: {stats.get('total_compras', 0)}")
                print(f"Compras pendientes: {stats.get('compras_pendientes', 0)}")
                print(f"Compras aprobadas: {stats.get('compras_aprobadas', 0)}")
        else:
            print(f"Error: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_dashboard()
    test_approve_compra()
