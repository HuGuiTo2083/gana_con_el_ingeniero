#!/usr/bin/env python3
"""
Script para probar que el formulario ya no muestre el modal de cantidad de boletos
"""

def test_formulario_sin_modal():
    """Instrucciones para probar que el modal ya no aparezca"""
    
    print("🧪 Probando formulario sin modal de cantidad de boletos...")
    
    print("\n📋 Instrucciones para probar:")
    print("1. Abre http://127.0.0.1:5000 en tu navegador")
    print("2. Ve al formulario de registro")
    print("3. En el campo 'Cantidad de Boletos':")
    print("   - Selecciona '2 boletos - 600 BS'")
    print("   - Selecciona '3 boletos - 900 BS'")
    print("   - Selecciona '4 boletos - 1,200 BS'")
    print("   - Selecciona '5 boletos - 1,500 BS'")
    print("4. Verifica que:")
    print("   ✅ El campo 'Monto' se llene automáticamente")
    print("   ✅ El campo 'Monto' cambie de color (azul)")
    print("   ❌ NO aparezca ningún modal o toast")
    print("   ❌ NO aparezca mensaje 'X boletos = Y BS'")
    
    print("\n🎯 Comportamiento esperado:")
    print("   - Al seleccionar cantidad → Solo se llena el monto")
    print("   - Sin modales molestos → Experiencia más limpia")
    print("   - Validación silenciosa → Solo cambios visuales sutiles")
    
    print("\n🔍 Qué verificar:")
    print("   - Campo monto se actualiza correctamente")
    print("   - Colores del campo cambian (azul cuando válido)")
    print("   - No hay popups o toasts")
    print("   - Formulario funciona normalmente al enviar")

def test_otros_toasts():
    """Verificar que otros toasts sí funcionen"""
    
    print("\n🧪 Verificando que otros toasts sí funcionen:")
    print("1. Intenta enviar el formulario vacío:")
    print("   ✅ Debe aparecer: 'Por favor completa todos los campos requeridos'")
    print("2. Intenta enviar con datos inválidos:")
    print("   ✅ Debe aparecer mensaje de error correspondiente")
    print("3. Si hay error de conexión:")
    print("   ✅ Debe aparecer: 'Error de conexión. Por favor intenta de nuevo.'")

if __name__ == "__main__":
    test_formulario_sin_modal()
    test_otros_toasts()
    
    print("\n✅ Pruebas completadas.")
    print("   El modal de cantidad de boletos ya no debería aparecer.")
    print("   Solo los toasts de error y validación deben funcionar.")
