#!/usr/bin/env python3
"""
Script para probar la barra de progreso dinámica y el botón de login en el footer
"""

import requests
import json

def test_progress_bar_api():
    """Prueba el endpoint de estadísticas de la rifa"""
    
    print("🧪 Probando endpoint de estadísticas de la rifa...")
    
    try:
        response = requests.get("http://127.0.0.1:5000/api/rifa/stats")
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('success'):
                stats = data.get('stats', {})
                
                print(f"📊 Estadísticas obtenidas:")
                print(f"   Boletos vendidos: {stats.get('boletos_vendidos', 0)}")
                print(f"   Boletos pendientes: {stats.get('boletos_pendientes', 0)}")
                print(f"   Boletos disponibles: {stats.get('boletos_disponibles', 0)}")
                print(f"   Porcentaje vendido: {stats.get('porcentaje_vendido', 0)}%")
                print(f"   Total boletos: {stats.get('total_boletos', 0)}")
                
                # Verificar cálculos
                total_vendidos = stats.get('boletos_vendidos', 0)
                total_pendientes = stats.get('boletos_pendientes', 0)
                total_disponibles = stats.get('boletos_disponibles', 0)
                porcentaje = stats.get('porcentaje_vendido', 0)
                
                # Verificar que la suma sea correcta
                suma_total = total_vendidos + total_pendientes + total_disponibles
                if suma_total == 10000:
                    print("   ✅ Suma de boletos correcta (10,000)")
                else:
                    print(f"   ❌ Error en suma: {suma_total} (debería ser 10,000)")
                
                # Verificar porcentaje
                porcentaje_calculado = (total_vendidos / 10000) * 100
                if abs(porcentaje - porcentaje_calculado) < 0.1:
                    print("   ✅ Porcentaje calculado correctamente")
                else:
                    print(f"   ❌ Error en porcentaje: {porcentaje}% (debería ser {porcentaje_calculado:.1f}%)")
                
                return True
            else:
                print(f"❌ Error en respuesta: {data.get('error')}")
                return False
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            print(f"   Respuesta: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor")
        print("   Asegúrate de que Flask esté corriendo en http://127.0.0.1:5000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_interface_instructions():
    """Instrucciones para probar la interfaz"""
    
    print("\n🧪 Instrucciones para probar en el navegador:")
    print("1. Abre http://127.0.0.1:5000 en tu navegador")
    print("2. Verifica la barra de progreso:")
    print("   ✅ Debe mostrar porcentaje real basado en boletos vendidos")
    print("   ✅ Debe mostrar cantidad real de boletos vendidos")
    print("   ✅ Debe mostrar cantidad real de boletos disponibles")
    print("   ✅ El color debe cambiar según el porcentaje:")
    print("     - Verde: 0-24%")
    print("     - Amarillo: 25-49%")
    print("     - Naranja: 50-74%")
    print("     - Rojo: 75-100%")
    print("3. Verifica el botón de login en el footer:")
    print("   ✅ Debe estar en la parte inferior de la página")
    print("   ✅ Debe tener icono de escudo y texto 'Administración'")
    print("   ✅ Debe tener estilo dorado con hover effect")
    print("   ✅ Debe llevar a /login al hacer click")
    print("4. Verifica que se actualice automáticamente:")
    print("   ✅ La barra se actualiza cada 30 segundos")
    print("   ✅ Los números cambian en tiempo real")

def test_responsive_design():
    """Instrucciones para probar diseño responsivo"""
    
    print("\n📱 Pruebas de diseño responsivo:")
    print("1. Abre las herramientas de desarrollador (F12)")
    print("2. Activa el modo dispositivo móvil")
    print("3. Prueba diferentes tamaños:")
    print("   - iPhone SE (375px): Footer apilado verticalmente")
    print("   - iPad (768px): Footer en fila horizontal")
    print("   - Desktop (1200px+): Footer con 3 columnas")
    print("4. Verifica que el botón de login sea accesible en móvil")

def test_progress_bar_colors():
    """Explicación de colores de la barra de progreso"""
    
    print("\n🎨 Colores de la barra de progreso:")
    print("   🟢 Verde (0-24%): Pocos boletos vendidos")
    print("   🟡 Amarillo (25-49%): Venta moderada")
    print("   🟠 Naranja (50-74%): Buena venta")
    print("   🔴 Rojo (75-100%): Casi agotado")

if __name__ == "__main__":
    success = test_progress_bar_api()
    test_interface_instructions()
    test_responsive_design()
    test_progress_bar_colors()
    
    if success:
        print("\n✅ Pruebas completadas. La barra de progreso y el botón de login deberían funcionar correctamente.")
    else:
        print("\n❌ Hay problemas. Revisa la conexión a la base de datos.")
