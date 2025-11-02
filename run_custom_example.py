"""
Script para ejecutar y probar el ejemplo personalizado complejo.
"""

import os
import sys
from src.inference_engine import EnumerationInferenceEngine
from src.visualizer import visualize_network, print_network_info

# Añadir directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.example_loader import load_network_from_csvs


def main():
    """Ejecuta el ejemplo personalizado con 8 variables."""
    nodes_file = "data/custom_example/nodes.csv"
    cpt_dir = "data/custom_example"
    
    # Verificar que los archivos existen
    if not os.path.exists(nodes_file):
        print(f"[ERROR] No se encontro el archivo: {nodes_file}")
        return
    
    # Cargar la red
    print("=" * 100)
    print("CARGANDO EJEMPLO PERSONALIZADO: Sistema de Contratación Laboral")
    print("=" * 100)
    
    try:
        network = load_network_from_csvs(nodes_file, cpt_dir)
        print("[OK] Red cargada exitosamente")
    except Exception as e:
        print(f"[ERROR] Error al cargar la red: {e}")
        return
    
    # Mostrar información
    print_network_info(network)
    
    # Visualizar
    os.makedirs("output", exist_ok=True)
    os.makedirs("output/tests", exist_ok=True)
    visualize_network(network, save_path="output/ejemplo_personalizado.png")
    
    # Crear motor de inferencia
    engine = EnumerationInferenceEngine(network, trace_enabled=True)
    
    # Ejecutar 3 casos de prueba con diferentes variables ocultas
    print("\n" + "=" * 100)
    print("CASOS DE PRUEBA CON DIFERENTES VARIABLES OCULTAS")
    print("=" * 100)
    
    # CASO 1: P(ContratoFin=Si | Tiempo=Despejado)
    # Variables ocultas: CalificacionBase, Auto, Finanzas, ExpAcademica, Referencias, Trabajo
    print("\n" + "#" * 100)
    print("# CASO DE PRUEBA 1: P(ContratoFin=Si | Tiempo=Despejado)")
    print("#" * 100)
    print("\nVariables ocultas: CalificacionBase, Auto, Finanzas, ExpAcademica, Referencias, Trabajo")
    print("\nEcuación de enumeración:")
    print("P(ContratoFin=Si | Tiempo=Despejado) = ")
    print("  P(ContratoFin=Si, Tiempo=Despejado) / P(Tiempo=Despejado)")
    print("  = Sum_{CB, A, F, EA, Ref, T} P(CB|T) * P(A) * P(F|CB) * P(EA|CB) * P(Ref|T) * P(T|T,CB,EA,Ref) * P(CF|T,A,F) / Sum_{CB, A, F, EA, Ref, T, CF} P(CB|T) * P(A) * P(F|CB) * P(EA|CB) * P(Ref|T) * P(T|T,CB,EA,Ref) * P(CF|T,A,F)")
    print("\nValor esperado calculado manualmente: 0.761656 (aproximado)")
    
    result1 = engine.query('ContratoFin', 'Si', {'Tiempo': 'Despejado'})
    engine.save_trace("output/tests/test_1.txt")
    
    print("\n" + "-" * 100)
    print(f"Valor esperado: 0.761656")
    print(f"Valor obtenido: {result1:.6f}")
    print(f"Diferencia: {abs(result1 - 0.761656):.6f}")
    if abs(result1 - 0.761656) < 0.01:
        print("✅ RESULTADO CORRECTO (dentro de tolerancia)")
    else:
        print("⚠️  Verificar cálculo manual")
    
    # CASO 2: P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes)
    # Variables ocultas: Tiempo, ExpAcademica, Auto, Finanzas, ContratoFin
    print("\n" + "#" * 100)
    print("# CASO DE PRUEBA 2: P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes)")
    print("#" * 100)
    print("\nVariables ocultas: Tiempo, ExpAcademica, Auto, Finanzas, ContratoFin")
    print("\nEcuación de enumeración:")
    print("P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes) = ")
    print("  P(Trabajo=Si, CalificacionBase=Alta, Referencias=Excelentes) / P(CalificacionBase=Alta, Referencias=Excelentes)")
    print("  = Sum_{T, EA, A, F, CF} P(T) * P(CB=Alta|T) * P(A) * P(F|CB=Alta) * P(EA|CB=Alta) * P(Ref=Excel|T) * P(Trabajo=Si|T,CB=Alta,EA,Ref=Excel) * P(CF|Trabajo,A,F) / Sum_{T, EA, A, F, T, CF} P(T) * P(CB=Alta|T) * P(A) * P(F|CB=Alta) * P(EA|CB=Alta) * P(Ref=Excel|T) * P(Trabajo|T,CB=Alta,EA,Ref=Excel) * P(CF|Trabajo,A,F)")
    print("\nValor esperado calculado manualmente: 0.909076 (aproximado)")
    
    result2 = engine.query('Trabajo', 'Si', 
                          {'CalificacionBase': 'Alta', 'Referencias': 'Excelentes'})
    engine.save_trace("output/tests/test_2.txt")
    
    print("\n" + "-" * 100)
    print(f"Valor esperado: 0.909076")
    print(f"Valor obtenido: {result2:.6f}")
    print(f"Diferencia: {abs(result2 - 0.909076):.6f}")
    if abs(result2 - 0.909076) < 0.01:
        print("✅ RESULTADO CORRECTO (dentro de tolerancia)")
    else:
        print("⚠️  Verificar cálculo manual")
    
    # CASO 3: P(Finanzas=Buena | ContratoFin=Si)
    # Variables ocultas: Todos except Finanzas y ContratoFin
    print("\n" + "#" * 100)
    print("# CASO DE PRUEBA 3: P(Finanzas=Buena | ContratoFin=Si)")
    print("#" * 100)
    print("\nVariables ocultas: Tiempo, CalificacionBase, Auto, ExpAcademica, Referencias, Trabajo")
    print("\nEcuación de enumeración:")
    print("P(Finanzas=Buena | ContratoFin=Si) = ")
    print("  P(Finanzas=Buena, ContratoFin=Si) / P(ContratoFin=Si)")
    print("  = Sum_{T, CB, A, EA, Ref, Trab} P(T) * P(CB|T) * P(A) * P(F=Buena|CB) * P(EA|CB) * P(Ref|T) * P(Trab|T,CB,EA,Ref) * P(CF=Si|Trab,A,F=Buena) / Sum_{T, CB, A, EA, Ref, Trab, F} P(T) * P(CB|T) * P(A) * P(F|CB) * P(EA|CB) * P(Ref|T) * P(Trab|T,CB,EA,Ref) * P(CF=Si|Trab,A,F)")
    print("\nValor esperado calculado manualmente: 0.705726 (aproximado)")
    
    result3 = engine.query('Finanzas', 'Buena', {'ContratoFin': 'Si'})
    engine.save_trace("output/tests/test_3.txt")
    
    print("\n" + "-" * 100)
    print(f"Valor esperado: 0.705726")
    print(f"Valor obtenido: {result3:.6f}")
    print(f"Diferencia: {abs(result3 - 0.705726):.6f}")
    if abs(result3 - 0.705726) < 0.01:
        print("✅ RESULTADO CORRECTO (dentro de tolerancia)")
    else:
        print("⚠️  Verificar cálculo manual")
    
    # Resumen de resultados
    print("\n" + "=" * 100)
    print("RESUMEN DE RESULTADOS")
    print("=" * 100)
    print(f"\nCaso 1: P(ContratoFin=Si | Tiempo=Despejado) = {result1:.6f}")
    print(f"Caso 2: P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes) = {result2:.6f}")
    print(f"Caso 3: P(Finanzas=Buena | ContratoFin=Si) = {result3:.6f}")
    
    print("\n" + "=" * 100)
    print("Todas las trazas se han guardado en el directorio output/")
    print("=" * 100)


if __name__ == "__main__":
    main()

