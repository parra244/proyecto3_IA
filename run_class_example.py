"""
Script para ejecutar el ejemplo de clase cuando esté disponible.
"""

import os
import sys
from src.inference_engine import EnumerationInferenceEngine
from src.visualizer import visualize_network, print_network_info

# Añadir directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.example_loader import load_network_from_csvs


def main():
    """Ejecuta el ejemplo dado en clase."""
    nodes_file = "data/class_example/nodes.csv"
    cpt_dir = "data/class_example"
    
    # Verificar que los archivos existen
    if not os.path.exists(nodes_file):
        print(f"[ERROR]  No se encontró el archivo: {nodes_file}")
        print("\nPara usar este script, añade los archivos del ejemplo de clase en:")
        print(f"  {nodes_file}")
        print(f"  {cpt_dir}/cpt_*.csv")
        return
    
    # Cargar la red
    print("=" * 80)
    print("CARGANDO EJEMPLO DE CLASE")
    print("=" * 80)
    
    try:
        network = load_network_from_csvs(nodes_file, cpt_dir)
        print("[OK] Red cargada exitosamente")
    except Exception as e:
        print(f"[ERROR]  Error al cargar la red: {e}")
        return
    
    # Mostrar información
    print_network_info(network)
    
    # Visualizar
    os.makedirs("output", exist_ok=True)
    visualize_network(network, save_path="output/ejemplo_clase.png")
    
    # Crear motor de inferencia
    engine = EnumerationInferenceEngine(network, trace_enabled=True)
    
    # Ejecutar consultas del ejemplo de clase
    print("\n" + "=" * 80)
    print("EJECUTANDO CONSULTAS DEL EJEMPLO DE CLASE")
    print("=" * 80)
    
    # Consulta principal del ejemplo: P(Appointment | Rain=light, Maintenance=no)
    print("\n" + "#" * 80)
    print("# CONSULTA DEL EJEMPLO DE CLASE")
    print("# P(Appointment | Rain=light, Maintenance=no)")
    print("#" * 80)
    print("\nVariables ocultas: Train")
    print("\nEcuacion de enumeracion:")
    print("P(Appointment | light ^ no) = alpha * P(Appointment ^ light ^ no)")
    print("  = alpha * Sum_Train P(light) * P(no|light) * P(Train|light^no) * P(Appointment|Train)")
    print("\nValores esperados (segun el ejemplo):")
    print("  P(Appointment=attend | light ^ no) = 0.81")
    print("  P(Appointment=miss | light ^ no) = 0.19")
    
    os.makedirs("output/tests", exist_ok=True)
    
    # Calcular P(Appointment=attend | Rain=light, Maintenance=no)
    print("\n" + "-" * 80)
    print("Cálculo de P(Appointment=attend | Rain=light, Maintenance=no)")
    print("-" * 80)
    result_attend = engine.query('Appointment', 'attend', 
                                  {'Rain': 'light', 'Maintenance': 'no'})
    engine.save_trace("output/tests/clase_attend.txt")
    
    print("\n" + "-" * 80)
    print(f"Valor esperado: 0.81")
    print(f"Valor obtenido: {result_attend:.6f}")
    print(f"Diferencia: {abs(result_attend - 0.81):.6f}")
    if abs(result_attend - 0.81) < 0.01:
        print("[OK] RESULTADO CORRECTO (dentro de tolerancia)")
    else:
        print("[WARNING] Verificar calculo")
    
    # Calcular P(Appointment=miss | Rain=light, Maintenance=no)
    print("\n" + "-" * 80)
    print("Cálculo de P(Appointment=miss | Rain=light, Maintenance=no)")
    print("-" * 80)
    result_miss = engine.query('Appointment', 'miss', 
                               {'Rain': 'light', 'Maintenance': 'no'})
    engine.save_trace("output/tests/clase_miss.txt")
    
    print("\n" + "-" * 80)
    print(f"Valor esperado: 0.19")
    print(f"Valor obtenido: {result_miss:.6f}")
    print(f"Diferencia: {abs(result_miss - 0.19):.6f}")
    if abs(result_miss - 0.19) < 0.01:
        print("[OK] RESULTADO CORRECTO (dentro de tolerancia)")
    else:
        print("[WARNING] Verificar calculo")
    
    # Verificar que la suma sea 1 (normalización)
    print("\n" + "-" * 80)
    print("Verificación de normalización:")
    print(f"P(attend|light^no) + P(miss|light^no) = {result_attend:.6f} + {result_miss:.6f} = {result_attend + result_miss:.6f}")
    if abs((result_attend + result_miss) - 1.0) < 0.0001:
        print("[OK] Normalizacion correcta (suma = 1.0)")
    else:
        print("[WARNING] La suma deberia ser 1.0")
    
    # Resumen
    print("\n" + "=" * 80)
    print("RESUMEN DE RESULTADOS")
    print("=" * 80)
    print(f"\nP(Appointment=attend | Rain=light, Maintenance=no) = {result_attend:.6f}")
    print(f"P(Appointment=miss | Rain=light, Maintenance=no) = {result_miss:.6f}")
    print(f"\nTrazas guardadas en: output/tests/clase_attend.txt y clase_miss.txt")


if __name__ == "__main__":
    main()

