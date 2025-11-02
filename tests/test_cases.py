"""
Casos de prueba para el Motor de Inferencia por Enumeración.
"""

import os
import sys

# Añadir directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.bayesian_network import BayesianNetwork
from src.inference_engine import EnumerationInferenceEngine
from src.visualizer import print_network_info


def run_test_case(test_name: str, network: BayesianNetwork, 
                 query_var: str, query_val: str, evidence: dict,
                 expected_value: float = None, tolerance: float = 0.001):
    """
    Ejecuta un caso de prueba y compara con el valor esperado.
    
    Args:
        test_name: Nombre del caso de prueba
        network: Red bayesiana
        query_var: Variable de consulta
        query_val: Valor de la variable
        evidence: Evidencia
        expected_value: Valor esperado (para validación)
        tolerance: Tolerancia para comparación
    """
    print("\n" + "=" * 100)
    print(f"CASO DE PRUEBA: {test_name}")
    print("=" * 100)
    
    engine = EnumerationInferenceEngine(network, trace_enabled=True)
    
    result = engine.query(query_var, query_val, evidence)
    
    # Guardar traza
    os.makedirs("output/tests", exist_ok=True)
    trace_filename = f"output/tests/{test_name.replace(' ', '_').lower()}.txt"
    engine.save_trace(trace_filename)
    
    # Comparar con valor esperado si está disponible
    if expected_value is not None:
        print("\n" + "-" * 100)
        print(f"COMPARACIÓN:")
        print(f"  Valor esperado: {expected_value:.6f}")
        print(f"  Valor obtenido: {result:.6f}")
        print(f"  Diferencia:     {abs(result - expected_value):.6f}")
        
        if abs(result - expected_value) < tolerance:
            print(f"  ✅ PASÓ - La diferencia está dentro de la tolerancia ({tolerance})")
        else:
            print(f"  ❌ FALLÓ - La diferencia excede la tolerancia")
    
    return result


def test_simple_network():
    """Pruebas con la red simple de ejemplo."""
    from src.example_loader import create_sample_network
    
    print("\n" + "#" * 100)
    print("# CONJUNTO DE PRUEBAS 1: RED SIMPLE")
    print("#" * 100)
    
    network = create_sample_network()
    print_network_info(network)
    
    # Test 1: P(GrassWet=True | Rain=True)
    run_test_case(
        test_name="Test 1: P(GrassWet=True | Rain=True)",
        network=network,
        query_var='GrassWet',
        query_val='True',
        evidence={'Rain': 'True'}
    )
    
    # Test 2: P(Rain=True | GrassWet=True)
    run_test_case(
        test_name="Test 2: P(Rain=True | GrassWet=True)",
        network=network,
        query_var='Rain',
        query_val='True',
        evidence={'GrassWet': 'True'}
    )
    
    # Test 3: P(Sprinkler=True)
    run_test_case(
        test_name="Test 3: P(Sprinkler=True) - Probabilidad marginal",
        network=network,
        query_var='Sprinkler',
        query_val='True',
        evidence={}
    )


def main():
    """Ejecutar todos los casos de prueba."""
    print("=" * 100)
    print("EJECUTANDO CASOS DE PRUEBA")
    print("=" * 100)
    
    test_simple_network()
    
    print("\n" + "=" * 100)
    print("TODOS LOS CASOS DE PRUEBA COMPLETADOS")
    print("=" * 100)


if __name__ == "__main__":
    main()

