"""
Script de prueba rápida para verificar que todo funciona.
"""

import os
import sys

# Añadir directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_simple_network():
    """Prueba básica con la red simple."""
    print("=" * 80)
    print("PRUEBA RÁPIDA: RED SIMPLE")
    print("=" * 80)
    
    from src.example_loader import create_sample_network
    from src.inference_engine import EnumerationInferenceEngine
    
    network = create_sample_network()
    
    print(f"Nodos: {network.get_nodes()}")
    print(f"Orden topológico: {network.topological_order()}")
    
    engine = EnumerationInferenceEngine(network, trace_enabled=False)
    
    # Consulta simple
    result = engine.query('GrassWet', 'True', {'Rain': 'True'})
    print(f"\nP(GrassWet=True | Rain=True) = {result:.6f}")
    
    print("\nOK Prueba básica completada exitosamente")


def test_custom_network():
    """Prueba básica con la red personalizada."""
    print("\n" + "=" * 80)
    print("PRUEBA RÁPIDA: RED PERSONALIZADA")
    print("=" * 80)
    
    from src.example_loader import load_network_from_csvs
    
    nodes_file = "data/custom_example/nodes.csv"
    cpt_dir = "data/custom_example"
    
    if not os.path.exists(nodes_file):
        print(f"[ERROR]  No se encontró: {nodes_file}")
        return
    
    try:
        network = load_network_from_csvs(nodes_file, cpt_dir)
        print(f"Nodos: {network.get_nodes()}")
        print(f"Orden topológico: {network.topological_order()}")
        
        from src.inference_engine import EnumerationInferenceEngine
        engine = EnumerationInferenceEngine(network, trace_enabled=False)
        
        # Consulta simple
        result = engine.query('ContratoFin', 'Si', {'Tiempo': 'Despejado'})
        print(f"\nP(ContratoFin=Si | Tiempo=Despejado) = {result:.6f}")
        
        print("\nOK Red personalizada cargada y probada exitosamente")
    except Exception as e:
        print(f"[ERROR]  Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_simple_network()
    test_custom_network()
    
    print("\n" + "=" * 80)
    print("PRUEBAS RÁPIDAS COMPLETADAS")
    print("=" * 80)

