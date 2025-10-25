#!/usr/bin/env python3
"""
Script para probar el rechazo y eliminación de compras
"""

import requests
import json

def test_reject_compra():
    """Prueba el endpoint de rechazar compra"""
    
    # Primero obtener las compras pendientes
    dashboard_url = "http://127.0.0.1:5000/api/admin/dashboard"
    
    print("🧪 Obteniendo compras pendientes...")
    try:
        response = requests.get(dashboard_url)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                compras_pendientes = data.get('compras_pendientes', [])
                if compras_pendientes:
                    compra_id = compras_pendientes[0]['id']
                    print(f"📋 Compra encontrada: {compra_id}")
                    
                    # Ahora rechazar la compra
                    reject_url = f"http://127.0.0.1:5000/api/admin/compra/{compra_id}/estado"
                    reject_data = {
                        "estado": "rechazada",
                        "comentarios": "Prueba de rechazo - eliminación completa"
                    }
                    
                    print(f"🗑️ Rechazando compra: {compra_id}")
                    print(f"URL: {reject_url}")
                    print(f"Datos: {json.dumps(reject_data, indent=2)}")
                    
                    response = requests.post(reject_url, json=reject_data)
                    
                    print(f"\n📊 Respuesta:")
                    print(f"Status Code: {response.status_code}")
                    
                    try:
                        response_data = response.json()
                        print(f"JSON Response: {json.dumps(response_data, indent=2)}")
                        
                        if response_data.get('compra_eliminada'):
                            print("✅ Compra eliminada exitosamente")
                        else:
                            print("⚠️ Compra rechazada pero no eliminada")
                            
                    except:
                        print(f"Text Response: {response.text}")
                        
                else:
                    print("❌ No hay compras pendientes para probar")
            else:
                print(f"❌ Error en dashboard: {data.get('error')}")
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("   Asegúrate de que Flask esté corriendo en http://127.0.0.1:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_dashboard_after_reject():
    """Verifica el dashboard después del rechazo"""
    
    print("\n🧪 Verificando dashboard después del rechazo...")
    
    try:
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                compras_pendientes = data.get('compras_pendientes', [])
                boletos_tickera = data.get('boletos_tickera', [])
                
                print(f"📊 Estadísticas actualizadas:")
                print(f"   Total compras: {stats.get('total_compras', 0)}")
                print(f"   Compras pendientes: {stats.get('compras_pendientes', 0)}")
                print(f"   Compras aprobadas: {stats.get('compras_aprobadas', 0)}")
                print(f"   Compras rechazadas: {stats.get('compras_rechazadas', 0)}")
                print(f"   Boletos en tickera: {len(boletos_tickera)}")
                print(f"   Compras pendientes restantes: {len(compras_pendientes)}")
                
                if len(compras_pendientes) == 0:
                    print("✅ No hay compras pendientes (eliminación exitosa)")
                else:
                    print("⚠️ Aún hay compras pendientes")
                    
            else:
                print(f"❌ Error: {data.get('error')}")
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_reject_compra()
    test_dashboard_after_reject()
