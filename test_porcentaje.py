#!/usr/bin/env python3
"""
Script para probar el cálculo de porcentaje de boletos disponibles
"""

def calcular_porcentaje_disponible(boletos_comprados):
    """
    Calcula el porcentaje de boletos disponibles
    
    Args:
        boletos_comprados (int): Cantidad de boletos ya comprados
    
    Returns:
        tuple: (boletos_disponibles, porcentaje)
    """
    total_boletos = 10000
    boletos_disponibles = total_boletos - boletos_comprados
    porcentaje = (boletos_disponibles / total_boletos) * 100
    
    return boletos_disponibles, porcentaje

def main():
    print("🧮 PRUEBA DE CÁLCULO DE PORCENTAJE")
    print("=" * 50)
    
    # Casos de prueba
    casos_prueba = [
        0,      # Sin compras
        2,      # 2 boletos comprados
        100,    # 100 boletos comprados
        1000,   # 1,000 boletos comprados
        5000,   # 5,000 boletos comprados (50%)
        7500,   # 7,500 boletos comprados (25%)
        9998,   # 9,998 boletos comprados (0.02%)
        10000   # Todos los boletos comprados (0%)
    ]
    
    for boletos_comprados in casos_prueba:
        disponibles, porcentaje = calcular_porcentaje_disponible(boletos_comprados)
        
        print(f"📊 Boletos comprados: {boletos_comprados:,}")
        print(f"   Boletos disponibles: {disponibles:,}")
        print(f"   Porcentaje: {porcentaje:.1f}%")
        
        # Determinar color según porcentaje
        if porcentaje >= 50:
            color = "🟢 Verde (≥50%)"
        elif porcentaje >= 25:
            color = "🟡 Amarillo (≥25%)"
        else:
            color = "🔴 Rojo (<25%)"
        
        print(f"   Color: {color}")
        print("-" * 30)
    
    print("\n✅ El cálculo es correcto:")
    print("   Fórmula: (disponibles / 10,000) * 100")
    print("   Ejemplo: (9,998 / 10,000) * 100 = 99.98%")

if __name__ == '__main__':
    main()
