#!/usr/bin/env python3
"""
Script para probar la interfaz compacta de la tickera
"""

import requests
import json

def test_compact_interface():
    """Prueba la interfaz compacta de la tickera"""
    
    print("🧪 Probando interfaz compacta de la tickera...")
    
    try:
        # Obtener datos del dashboard
        response = requests.get("http://127.0.0.1:5000/api/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                stats = data.get('stats', {})
                
                print(f"📊 Verificando formato de montos:")
                print(f"   Monto total aprobado: {stats.get('monto_total_aprobado', 0)} BS")
                print(f"   Monto pendiente: {stats.get('monto_pendiente', 0)} BS")
                
                # Verificar que no hay decimales
                monto_aprobado = stats.get('monto_total_aprobado', 0)
                monto_pendiente = stats.get('monto_pendiente', 0)
                
                if isinstance(monto_aprobado, (int, float)):
                    if monto_aprobado == int(monto_aprobado):
                        print("   ✅ Monto aprobado sin decimales")
                    else:
                        print("   ⚠️ Monto aprobado tiene decimales")
                
                if isinstance(monto_pendiente, (int, float)):
                    if monto_pendiente == int(monto_pendiente):
                        print("   ✅ Monto pendiente sin decimales")
                    else:
                        print("   ⚠️ Monto pendiente tiene decimales")
                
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

def test_interface_instructions():
    """Instrucciones para probar la interfaz compacta"""
    
    print("\n🧪 Instrucciones para probar la interfaz compacta:")
    print("1. Abre http://127.0.0.1:5000/admin en tu navegador")
    print("2. Ve a la sección 'Tickera'")
    print("3. Verifica que la interfaz esté compacta:")
    print("   ✅ Todos los controles en una sola fila")
    print("   ✅ Búsqueda, filtros y contador alineados")
    print("   ✅ Sin espacios excesivos entre elementos")
    print("4. Prueba en diferentes tamaños de pantalla:")
    print("   - Desktop: Todo en una fila")
    print("   - Tablet: Elementos se ajustan pero compactos")
    print("   - Móvil: Se apilan pero sin espacios grandes")
    print("5. Verifica que los montos no tengan decimales:")
    print("   - Ejemplo: '1,200 BS' en lugar de '1,200.00 BS'")

def test_mobile_responsive():
    """Instrucciones para probar responsividad móvil"""
    
    print("\n📱 Pruebas de responsividad móvil:")
    print("1. Abre las herramientas de desarrollador (F12)")
    print("2. Activa el modo dispositivo móvil")
    print("3. Prueba diferentes tamaños:")
    print("   - iPhone SE (375px): Controles apilados compactos")
    print("   - iPad (768px): Controles en fila pero ajustados")
    print("   - Desktop (1200px+): Todo en una fila")
    print("4. Verifica que no haya scroll horizontal")
    print("5. Confirma que los botones sean fáciles de tocar")

if __name__ == "__main__":
    success = test_compact_interface()
    test_interface_instructions()
    test_mobile_responsive()
    
    if success:
        print("\n✅ Pruebas completadas. La interfaz debería estar compacta y sin decimales.")
    else:
        print("\n❌ Hay problemas con los datos. Revisa la conexión a la base de datos.")
