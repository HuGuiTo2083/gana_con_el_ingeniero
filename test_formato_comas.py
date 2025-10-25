#!/usr/bin/env python3
"""
Script para probar el formato correcto con comas como separador de miles
"""

import requests
import json

def test_comma_format():
    """Prueba el formato con comas como separador de miles"""
    
    print("🧪 Probando formato con comas como separador de miles...")
    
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
                print(f"   Boletos disponibles: {stats.get('boletos_disponibles', 0)}")
                
                # Simular el formato que debería aparecer
                monto_aprobado = stats.get('monto_total_aprobado', 0)
                monto_pendiente = stats.get('monto_pendiente', 0)
                boletos_disponibles = stats.get('boletos_disponibles', 0)
                
                # Formatear como lo hace el JavaScript (en-US = comas)
                def format_with_commas(amount):
                    return f"{amount:,}"
                
                print(f"\n💰 Formato esperado (con comas):")
                print(f"   Monto aprobado: {format_with_commas(monto_aprobado)} BS")
                print(f"   Monto pendiente: {format_with_commas(monto_pendiente)} BS")
                print(f"   Boletos disponibles: {format_with_commas(boletos_disponibles)}")
                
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
    """Muestra ejemplos del formato correcto con comas"""
    
    print("\n📋 Ejemplos de formato correcto (con comas):")
    
    # Simular diferentes montos
    montos = [600, 1200, 1500, 3000, 15000, 100000, 2000000]
    
    for monto in montos:
        # Formato con comas (separador de miles)
        formatted = f"{monto:,}"
        print(f"   {monto} → {formatted} BS")
    
    print("\n✅ Formato correcto:")
    print("   - Coma (,) como separador de miles")
    print("   - Sin decimales")
    print("   - 'BS' al final")
    
    print("\n❌ Formato incorrecto (antes):")
    print("   - Punto (.) como separador de miles")
    print("   - Ejemplo: 2.000 en lugar de 2,000")

def test_interface_instructions():
    """Instrucciones para probar en la interfaz"""
    
    print("\n🧪 Instrucciones para probar en el navegador:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Ve al dashboard principal")
    print("3. Verifica los montos en las tarjetas:")
    print("   - 'Ingresos Totales'")
    print("   - 'Ingresos Pendientes'")
    print("   - 'Boletos Disponibles'")
    print("4. Verifica que el formato sea:")
    print("   ✅ '1,200 BS' (con coma como separador)")
    print("   ✅ '15,000 BS' (con coma como separador)")
    print("   ✅ '2,000' boletos (con coma como separador)")
    print("5. Ve a 'Ventas Pendientes' y verifica:")
    print("   ✅ Montos en la lista también con formato correcto")
    print("6. Ve a 'Tickera' y verifica:")
    print("   ✅ Contador de boletos con formato correcto")
    print("   ✅ 'Mostrando: 10,000 boletos' (con coma)")

def test_specific_cases():
    """Prueba casos específicos"""
    
    print("\n🔍 Casos específicos a verificar:")
    print("   - 2,000 BS (no 2.000 BS)")
    print("   - 15,000 BS (no 15.000 BS)")
    print("   - 100,000 BS (no 100.000 BS)")
    print("   - 1,000,000 BS (no 1.000.000 BS)")
    print("   - 10,000 boletos (no 10.000 boletos)")

if __name__ == "__main__":
    success = test_comma_format()
    test_format_examples()
    test_interface_instructions()
    test_specific_cases()
    
    if success:
        print("\n✅ Pruebas completadas. Los montos deberían usar comas como separador de miles.")
    else:
        print("\n❌ Hay problemas con los datos. Revisa la conexión a la base de datos.")
