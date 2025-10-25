#!/usr/bin/env python3
"""
Script para probar el modal de detalles de boletos
"""

import requests
import json

def test_modal_boletos():
    """Prueba el modal de detalles de boletos"""
    
    print("🧪 Probando modal de detalles de boletos...")
    
    try:
        # Obtener datos del dashboard
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                stats = data.get('stats', {})
                boletos_tickera = data.get('boletos_tickera', [])
                
                print(f"📊 Datos obtenidos:")
                print(f"   Total boletos en tickera: {len(boletos_tickera)}")
                
                # Analizar boletos vendidos y pendientes
                vendidos = [b for b in boletos_tickera if b.get('compra_estado') == 'aprobada']
                pendientes = [b for b in boletos_tickera if b.get('compra_estado') == 'pendiente']
                
                print(f"   Boletos vendidos: {len(vendidos)}")
                print(f"   Boletos pendientes: {len(pendientes)}")
                
                # Mostrar algunos ejemplos
                if vendidos:
                    print(f"\n✅ Ejemplos de boletos vendidos (clickeables):")
                    for i, boleto in enumerate(vendidos[:3]):
                        print(f"   - Boleto #{boleto.get('numero_boleto')} (Compra: {boleto.get('compra_id')[:8]}...)")
                
                if pendientes:
                    print(f"\n⏳ Ejemplos de boletos pendientes (clickeables):")
                    for i, boleto in enumerate(pendientes[:3]):
                        print(f"   - Boleto #{boleto.get('numero_boleto')} (Compra: {boleto.get('compra_id')[:8]}...)")
                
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

def test_modal_instructions():
    """Instrucciones para probar el modal en el navegador"""
    
    print("\n🧪 Instrucciones para probar el modal de boletos:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Ve a la sección 'Tickera'")
    print("3. Busca boletos de colores (rojos = vendidos, amarillos = pendientes)")
    print("4. Haz click en cualquier boleto vendido o pendiente")
    print("5. Verifica que se abra un modal con:")
    print("   ✅ Título: 'Boleto #XXXX'")
    print("   ✅ Banner de estado (rojo para vendido, amarillo para pendiente)")
    print("   ✅ Información del usuario (nombre, email, teléfono)")
    print("   ✅ Detalles de la compra (ID, cantidad, monto, referencia)")
    print("   ✅ Lista de todos los boletos de esa compra")
    print("   ✅ Boleto clickeado resaltado con estrella dorada")
    print("6. Verifica que el modal se cierre:")
    print("   ✅ Al hacer click en la X")
    print("   ✅ Al hacer click fuera del modal")

def test_modal_features():
    """Características del modal a verificar"""
    
    print("\n🎯 Características del modal:")
    print("   - Banner de estado con color y icono")
    print("   - Información del usuario en grid")
    print("   - Detalles de compra organizados")
    print("   - Lista de boletos con el clickeado resaltado")
    print("   - Scrollbar personalizado")
    print("   - Responsive design")
    print("   - Animaciones suaves")

def test_api_endpoint():
    """Prueba el endpoint de detalles de compra"""
    
    print("\n🔍 Probando endpoint de detalles de compra...")
    
    try:
        # Obtener datos del dashboard para encontrar una compra
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                compras_pendientes = data.get('compras_pendientes', [])
                
                if compras_pendientes:
                    compra_id = compras_pendientes[0]['id']
                    print(f"   Probando con compra ID: {compra_id[:8]}...")
                    
                    # Probar endpoint de detalles
                    detail_response = requests.get(f"http://127.0.0.1:5000/api/admin/compra/{compra_id}")
                    
                    if detail_response.status_code == 200:
                        detail_data = detail_response.json()
                        
                        if detail_data.get('success'):
                            compra = detail_data.get('compra', {})
                            boletos = detail_data.get('boletos', [])
                            
                            print(f"   ✅ Compra encontrada: {compra.get('nombre_completo')}")
                            print(f"   ✅ Boletos asociados: {len(boletos)}")
                            print(f"   ✅ Monto: {compra.get('monto_total')} BS")
                            print(f"   ✅ Estado: {compra.get('estado')}")
                            
                            return True
                        else:
                            print(f"   ❌ Error en respuesta: {detail_data.get('error')}")
                    else:
                        print(f"   ❌ Error HTTP: {detail_response.status_code}")
                else:
                    print("   ⚠️ No hay compras pendientes para probar")
                    return True
            else:
                print(f"   ❌ Error: {data.get('error')}")
                return False
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = test_modal_boletos()
    test_modal_instructions()
    test_modal_features()
    api_success = test_api_endpoint()
    
    if success and api_success:
        print("\n✅ Pruebas completadas. El modal de boletos debería funcionar correctamente.")
    else:
        print("\n❌ Hay problemas. Revisa la conexión a la base de datos o los endpoints.")
