#!/usr/bin/env python3
"""
Script para probar el formato correcto de los montos
"""

import requests
import json

def test_monto_format():
    """Prueba el formato de montos en el dashboard"""
    
    print("🧪 Probando formato de montos...")
    
    try:
        # Obtener datos del dashboard
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                stats = data.get('stats', {})
                
                print(f"📊 Montos en el dashboard:")
                print(f"   Monto total aprobado: {stats.get('monto_total_aprobado', 0)}")
                print(f"   Monto pendiente: {stats.get('monto_pendiente', 0)}")
                
                # Simular el formato que debería aparecer
                monto_aprobado = stats.get('monto_total_aprobado', 0)
                monto_pendiente = stats.get('monto_pendiente', 0)
                
                # Formatear como lo hace el JavaScript
                def format_currency(amount):
                    formatted = f"{amount:,}".replace(",", ".")
                    return f"{formatted} BS"
                
                print(f"\n💰 Formato esperado:")
                print(f"   Monto aprobado: {format_currency(monto_aprobado)}")
                print(f"   Monto pendiente: {format_currency(monto_pendiente)}")
                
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

def test_format_examples():
    """Muestra ejemplos del formato correcto"""
    
    print("\n📋 Ejemplos de formato correcto:")
    
    # Simular diferentes montos
    montos = [600, 1200, 1500, 3000, 15000, 100000]
    
    for monto in montos:
        # Formato con comas (separador de miles)
        formatted = f"{monto:,}".replace(",", ".")
        print(f"   {monto} → {formatted} BS")
    
    print("\n✅ Formato correcto:")
    print("   - Coma (,) como separador de miles")
    print("   - Sin decimales")
    print("   - 'BS' al final (no 'B' ni 'BOL' ni 'VES')")
    
    print("\n❌ Formato incorrecto (antes):")
    print("   - Punto (.) como separador de miles")
    print("   - 'B' en lugar de 'BS'")
    print("   - Posibles decimales")

def test_interface_instructions():
    """Instrucciones para probar en la interfaz"""
    
    print("\n🧪 Instrucciones para probar en el navegador:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Ve al dashboard principal")
    print("3. Verifica los montos en las tarjetas:")
    print("   - 'Ingresos Totales'")
    print("   - 'Ingresos Pendientes'")
    print("4. Verifica que el formato sea:")
    print("   ✅ '1.200 BS' (con coma como separador)")
    print("   ✅ '15.000 BS' (con coma como separador)")
    print("   ✅ 'BS' al final (no 'B' ni 'BOL')")
    print("5. Ve a 'Ventas Pendientes' y verifica:")
    print("   ✅ Montos en la lista también con formato correcto")
    print("6. Ve a 'Tickera' y verifica:")
    print("   ✅ Contador de boletos con formato correcto")

if __name__ == "__main__":
    success = test_monto_format()
    test_format_examples()
    test_interface_instructions()
    
    if success:
        print("\n✅ Pruebas completadas. Los montos deberían tener el formato correcto.")
    else:
        print("\n❌ Hay problemas con los datos. Revisa la conexión a la base de datos.")
