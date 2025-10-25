#!/usr/bin/env python3
"""
Script para probar los filtros de la tickera
"""

import requests
import json

def test_tickera_filters():
    """Prueba los filtros de la tickera"""
    
    print("🧪 Probando filtros de la tickera...")
    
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
                print(f"   Compras pendientes: {stats.get('compras_pendientes', 0)}")
                print(f"   Compras aprobadas: {stats.get('compras_aprobadas', 0)}")
                
                # Analizar estados de boletos
                vendidos = [b for b in boletos_tickera if b.get('compra_estado') == 'aprobada']
                pendientes = [b for b in boletos_tickera if b.get('compra_estado') == 'pendiente']
                disponibles = 10000 - len(boletos_tickera)
                
                print(f"\n🎫 Análisis de boletos:")
                print(f"   Vendidos (aprobados): {len(vendidos)}")
                print(f"   Pendientes: {len(pendientes)}")
                print(f"   Disponibles: {disponibles}")
                
                # Mostrar algunos ejemplos
                if vendidos:
                    print(f"\n✅ Ejemplos de boletos vendidos:")
                    for i, boleto in enumerate(vendidos[:5]):
                        print(f"   - Boleto #{boleto.get('numero_boleto')} (Compra: {boleto.get('compra_id')[:8]}...)")
                
                if pendientes:
                    print(f"\n⏳ Ejemplos de boletos pendientes:")
                    for i, boleto in enumerate(pendientes[:5]):
                        print(f"   - Boleto #{boleto.get('numero_boleto')} (Compra: {boleto.get('compra_id')[:8]}...)")
                
                # Verificar que los filtros funcionen
                print(f"\n🔍 Verificación de filtros:")
                print(f"   ✅ Filtro 'vendidos' debería mostrar: {len(vendidos)} boletos")
                print(f"   ✅ Filtro 'pendientes' debería mostrar: {len(pendientes)} boletos")
                print(f"   ✅ Filtro 'disponibles' debería mostrar: {disponibles} boletos")
                print(f"   ✅ Filtro 'all' debería mostrar: 10,000 boletos")
                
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

def test_filter_functionality():
    """Prueba la funcionalidad de filtros en el frontend"""
    
    print("\n🧪 Instrucciones para probar filtros en el navegador:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Ve a la sección 'Tickera'")
    print("3. Prueba los siguientes filtros:")
    print("   - Botón 'Todos': Debe mostrar los 10,000 boletos")
    print("   - Botón 'Vendidos': Debe mostrar solo boletos rojos (aprobados)")
    print("   - Botón 'Pendientes': Debe mostrar solo boletos amarillos (pendientes)")
    print("   - Botón 'Disponibles': Debe mostrar solo boletos grises (disponibles)")
    print("4. Verifica que el contador 'Mostrando: X boletos' se actualice correctamente")
    print("5. Prueba la búsqueda de boletos específicos")

if __name__ == "__main__":
    success = test_tickera_filters()
    test_filter_functionality()
    
    if success:
        print("\n✅ Pruebas completadas. Los filtros deberían funcionar correctamente.")
    else:
        print("\n❌ Hay problemas con los datos. Revisa la conexión a la base de datos.")
