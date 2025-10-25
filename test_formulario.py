#!/usr/bin/env python3
"""
Script para probar el formulario de registro
"""

import requests
import json

def test_registro_formulario():
    """Prueba el endpoint de registro con diferentes cantidades de boletos"""
    
    # URL del endpoint
    url = "http://127.0.0.1:5000/api/registrar"
    
    # Casos de prueba con diferentes cantidades de boletos
    casos_prueba = [
        {
            "nombre": "Juan Pérez",
            "telefono": "0412-1234567",
            "email": "juan@test.com",
            "cantidad_boletos": "2",
            "banco": "Banesco",
            "referencia": "TEST001",
            "monto": "600",
            "comentarios": "Prueba con 2 boletos"
        },
        {
            "nombre": "María González",
            "telefono": "0414-9876543",
            "email": "maria@test.com",
            "cantidad_boletos": "4",
            "banco": "Banesco",
            "referencia": "TEST002",
            "monto": "1200",
            "comentarios": "Prueba con 4 boletos"
        },
        {
            "nombre": "Carlos Rodríguez",
            "telefono": "0426-5555555",
            "email": "carlos@test.com",
            "cantidad_boletos": "5",
            "banco": "Banesco",
            "referencia": "TEST003",
            "monto": "1500",
            "comentarios": "Prueba con 5 boletos"
        }
    ]
    
    headers = {
        "Content-Type": "application/json"
    }
    
    for i, caso in enumerate(casos_prueba, 1):
        print(f"\n🧪 Prueba {i}: {caso['cantidad_boletos']} boletos")
        print(f"Nombre: {caso['nombre']}")
        print(f"Email: {caso['email']}")
        print(f"Cantidad: {caso['cantidad_boletos']} boletos")
        print(f"Monto: {caso['monto']} BS")
        
        try:
            response = requests.post(url, json=caso, headers=headers)
            
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    print("✅ Registro exitoso")
                    print(f"   Compra ID: {data.get('compra_id')}")
                    print(f"   Cantidad procesada: {data.get('cantidad_boletos')}")
                    print(f"   Monto total: {data.get('monto_total')} BS")
                    print(f"   Números asignados: {data.get('numeros_boletos')}")
                    
                    # Verificar que la cantidad sea correcta
                    cantidad_esperada = int(caso['cantidad_boletos'])
                    cantidad_procesada = data.get('cantidad_boletos', 0)
                    
                    if cantidad_procesada == cantidad_esperada:
                        print("✅ Cantidad de boletos correcta")
                    else:
                        print(f"❌ Error: Esperaba {cantidad_esperada}, recibió {cantidad_procesada}")
                        
                else:
                    print(f"❌ Error: {data.get('message')}")
            else:
                print(f"❌ Error HTTP: {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Mensaje: {error_data.get('message')}")
                except:
                    print(f"   Respuesta: {response.text}")
                    
        except requests.exceptions.ConnectionError:
            print("❌ Error: No se puede conectar al servidor")
            print("   Asegúrate de que Flask esté corriendo en http://127.0.0.1:5000")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def test_dashboard_after_registros():
    """Verifica el dashboard después de los registros"""
    
    print("\n🧪 Verificando dashboard después de los registros...")
    
    try:
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data.get('stats', {})
                compras_pendientes = data.get('compras_pendientes', [])
                boletos_tickera = data.get('boletos_tickera', [])
                
                print(f"📊 Estadísticas:")
                print(f"   Total compras: {stats.get('total_compras', 0)}")
                print(f"   Compras pendientes: {stats.get('compras_pendientes', 0)}")
                print(f"   Boletos en tickera: {len(boletos_tickera)}")
                print(f"   Compras pendientes: {len(compras_pendientes)}")
                
                # Mostrar detalles de compras pendientes
                if compras_pendientes:
                    print(f"\n📋 Compras pendientes:")
                    for compra in compras_pendientes:
                        print(f"   - {compra.get('nombre_completo')}: {compra.get('cantidad_boletos')} boletos, {compra.get('monto_total')} BS")
                        
            else:
                print(f"❌ Error: {data.get('error')}")
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_registro_formulario()
    test_dashboard_after_registros()
