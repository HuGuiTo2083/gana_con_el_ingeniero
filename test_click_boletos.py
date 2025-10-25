#!/usr/bin/env python3
"""
Script para probar el click en boletos de la tickera
"""

import requests
import json

def test_click_boletos():
    """Prueba el funcionamiento del click en boletos"""
    
    print("🧪 Probando click en boletos de la tickera...")
    
    try:
        # Obtener datos del dashboard
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                boletos_tickera = data.get('boletos_tickera', [])
                
                print(f"📊 Boletos en tickera: {len(boletos_tickera)}")
                
                # Buscar boletos vendidos y pendientes
                vendidos = [b for b in boletos_tickera if b.get('compra_estado') == 'aprobada']
                pendientes = [b for b in boletos_tickera if b.get('compra_estado') == 'pendiente']
                
                print(f"   Boletos vendidos: {len(vendidos)}")
                print(f"   Boletos pendientes: {len(pendientes)}")
                
                # Probar endpoint de detalles con un boleto vendido
                if vendidos:
                    boleto_test = vendidos[0]
                    compra_id = boleto_test.get('compra_id')
                    numero_boleto = boleto_test.get('numero_boleto')
                    
                    print(f"\n🔍 Probando con boleto vendido:")
                    print(f"   Número: #{numero_boleto}")
                    print(f"   Compra ID: {compra_id}")
                    
                    # Probar endpoint
                    detail_response = requests.get(f"http://127.0.0.1:5000/api/admin/compra/{compra_id}")
                    
                    if detail_response.status_code == 200:
                        detail_data = detail_response.json()
                        
                        if detail_data.get('success'):
                            compra = detail_data.get('compra', {})
                            boletos = detail_data.get('boletos', [])
                            
                            print(f"   ✅ Endpoint funciona correctamente")
                            print(f"   ✅ Compra: {compra.get('nombre_completo')}")
                            print(f"   ✅ Boletos asociados: {len(boletos)}")
                            print(f"   ✅ Monto: {compra.get('monto_total')} BS")
                            
                            return True
                        else:
                            print(f"   ❌ Error en respuesta: {detail_data.get('error')}")
                    else:
                        print(f"   ❌ Error HTTP: {detail_response.status_code}")
                        print(f"   Respuesta: {detail_response.text}")
                
                # Probar con boleto pendiente
                if pendientes:
                    boleto_test = pendientes[0]
                    compra_id = boleto_test.get('compra_id')
                    numero_boleto = boleto_test.get('numero_boleto')
                    
                    print(f"\n🔍 Probando con boleto pendiente:")
                    print(f"   Número: #{numero_boleto}")
                    print(f"   Compra ID: {compra_id}")
                    
                    # Probar endpoint
                    detail_response = requests.get(f"http://127.0.0.1:5000/api/admin/compra/{compra_id}")
                    
                    if detail_response.status_code == 200:
                        detail_data = detail_response.json()
                        
                        if detail_data.get('success'):
                            compra = detail_data.get('compra', {})
                            boletos = detail_data.get('boletos', [])
                            
                            print(f"   ✅ Endpoint funciona correctamente")
                            print(f"   ✅ Compra: {compra.get('nombre_completo')}")
                            print(f"   ✅ Boletos asociados: {len(boletos)}")
                            print(f"   ✅ Estado: {compra.get('estado')}")
                            
                            return True
                        else:
                            print(f"   ❌ Error en respuesta: {detail_data.get('error')}")
                    else:
                        print(f"   ❌ Error HTTP: {detail_response.status_code}")
                        print(f"   Respuesta: {detail_response.text}")
                
                if not vendidos and not pendientes:
                    print("   ⚠️ No hay boletos vendidos o pendientes para probar")
                    return True
                    
            else:
                print(f"❌ Error: {data.get('error')}")
                return False
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("   Asegúrate de que Flask esté corriendo en http://127.0.0.1:5000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_browser_instructions():
    """Instrucciones para probar en el navegador"""
    
    print("\n🧪 Instrucciones para probar en el navegador:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Abre las herramientas de desarrollador (F12)")
    print("3. Ve a la pestaña 'Console'")
    print("4. Ve a la sección 'Tickera'")
    print("5. Busca boletos de colores (rojos o amarillos)")
    print("6. Haz click en un boleto de color")
    print("7. Verifica en la consola que aparezcan estos mensajes:")
    print("   ✅ '🎫 Click en boleto #XXXX, compra: XXXXXXXX'")
    print("   ✅ '🔍 showBoletoDetails llamado con: {numeroBoleto: XXXX, compraId: XXXXXXXX}'")
    print("   ✅ '📡 Haciendo petición a: /api/admin/compra/XXXXXXXX'")
    print("   ✅ '📡 Respuesta recibida: 200 OK'")
    print("   ✅ '📊 Datos recibidos: {success: true, compra: {...}, boletos: [...]}'")
    print("   ✅ '✅ Mostrando modal para boleto #XXXX'")
    print("8. Si no aparecen estos mensajes, hay un problema con:")
    print("   - Los event listeners no se están agregando")
    print("   - El endpoint no responde correctamente")
    print("   - Hay errores en el JavaScript")

def test_debugging_steps():
    """Pasos para debuggear el problema"""
    
    print("\n🔧 Pasos para debuggear:")
    print("1. Verificar que los boletos tengan cursor pointer:")
    print("   - Los boletos vendidos/pendientes deben tener cursor: pointer")
    print("   - Los boletos disponibles no deben tener cursor pointer")
    print("2. Verificar en la consola del navegador:")
    print("   - Abrir F12 → Console")
    print("   - Hacer click en boleto")
    print("   - Ver si aparecen los mensajes de debug")
    print("3. Verificar el endpoint manualmente:")
    print("   - Abrir nueva pestaña")
    print("   - Ir a: http://127.0.0.1:5000/api/admin/compra/[COMPRA_ID]")
    print("   - Ver si devuelve JSON válido")
    print("4. Verificar que no hay errores JavaScript:")
    print("   - Revisar la consola por errores en rojo")
    print("   - Verificar que admin-dynamic.js se carga correctamente")

if __name__ == "__main__":
    success = test_click_boletos()
    test_browser_instructions()
    test_debugging_steps()
    
    if success:
        print("\n✅ Pruebas completadas. Revisa la consola del navegador para debug.")
    else:
        print("\n❌ Hay problemas. Revisa la conexión a la base de datos.")
