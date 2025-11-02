"""
Programa principal del Proyecto 3: Motor de Inferencia por Enumeración
"""

import os
from src.bayesian_network import BayesianNetwork
from src.inference_engine import EnumerationInferenceEngine
from src.visualizer import visualize_network, print_network_info
from src.example_loader import create_sample_network


def demonstrate_sample_network():
    """Demuestra el funcionamiento con una red de ejemplo simple."""
    print("\n" + "=" * 80)
    print("DEMOSTRACIÓN: RED DE EJEMPLO SIMPLE")
    print("=" * 80)
    
    # Crear red de ejemplo
    network = create_sample_network()
    
    # Mostrar información de la red
    print_network_info(network)
    
    # Visualizar el grafo
    visualize_network(network, save_path="output/ejemplo_simple.png")
    
    # Crear motor de inferencia
    engine = EnumerationInferenceEngine(network, trace_enabled=True)
    
    # Ejecutar consultas
    print("\n" + "=" * 80)
    print("EJECUTANDO CONSULTAS DE INFERENCIA")
    print("=" * 80)
    
    # Consulta 1: P(GrassWet=True | Rain=True)
    result1 = engine.query('GrassWet', 'True', {'Rain': 'True'})
    engine.save_trace("output/consulta_1.txt")
    
    print("\n" + "-" * 80)
    
    # Consulta 2: P(Rain=True | GrassWet=True)
    result2 = engine.query('Rain', 'True', {'GrassWet': 'True'})
    engine.save_trace("output/consulta_2.txt")
    
    print("\n" + "-" * 80)
    
    # Consulta 3: P(Sprinkler=True)
    result3 = engine.query('Sprinkler', 'True')
    engine.save_trace("output/consulta_3.txt")


def load_custom_network():
    """Carga una red personalizada desde archivos CSV."""
    nodes_file = input("\nIntroduce la ruta al archivo nodes.csv: ").strip()
    cpt_dir = input("Introduce la ruta al directorio con los archivos CPT: ").strip()
    
    if not os.path.exists(nodes_file) or not os.path.exists(cpt_dir):
        print("[ERROR]  Archivo o directorio no encontrado.")
        return
    
    print("\n" + "=" * 80)
    print("RED PERSONALIZADA")
    print("=" * 80)
    
    from src.example_loader import load_network_from_csvs
    try:
        network = load_network_from_csvs(nodes_file, cpt_dir)
        print_network_info(network)
        visualize_network(network, save_path="output/red_personalizada.png")
        
        engine = EnumerationInferenceEngine(network, trace_enabled=True)
        
        # Opciones de consulta interactivas
        while True:
            print("\n--- CONSULTAS ---")
            print("Introduce una consulta:")
            print("  Formato: Variable=Valor | Evidencia:Variable=Valor,...")
            print("  Ejemplo: GrassWet=True | Rain:True")
            print("  (presiona Enter vacío para salir)")
            
            query_input = input("Consulta: ").strip()
            if not query_input:
                break
            
            # Parsear consulta
            try:
                parts = query_input.split('|')
                
                if len(parts) < 1:
                    print("[ERROR]  Formato inválido. Debe incluir al menos: Variable=Valor")
                    continue
                
                query_part = parts[0].strip()
                
                if '=' not in query_part:
                    print("[ERROR]  Debe incluir Variable=Valor")
                    continue
                
                query_var, query_val = query_part.split('=', 1)
                query_var, query_val = query_var.strip(), query_val.strip()
                
                # Validar que la variable existe en la red
                if query_var not in network.get_nodes():
                    print(f"[ERROR]  La variable '{query_var}' no existe en la red.")
                    print(f"Variables disponibles: {', '.join(network.get_nodes())}")
                    continue
                
                evidence = {}
                if len(parts) >= 2 and parts[1].strip():
                    evidence_part = parts[1].strip()
                    for item in evidence_part.split(','):
                        item = item.strip()
                        if ':' in item:
                            evar, eval = item.split(':', 1)
                            evar, eval = evar.strip(), eval.strip()
                            if evar not in network.get_nodes():
                                print(f"[ERROR]  La variable de evidencia '{evar}' no existe en la red.")
                                break
                            evidence[evar] = eval
                        elif '=' in item:
                            evar, eval = item.split('=', 1)
                            evar, eval = evar.strip(), eval.strip()
                            if evar not in network.get_nodes():
                                print(f"[ERROR]  La variable de evidencia '{evar}' no existe en la red.")
                                break
                            evidence[evar] = eval
                
                # Ejecutar consulta
                print(f"\nEjecutando: P({query_var}={query_val}" + 
                      (f" | {evidence})" if evidence else ")") + "\n")
                result = engine.query(query_var, query_val, evidence)
                
                # Guardar traza con nombre único
                trace_filename = f"output/consulta_{query_var}_{query_val.replace(' ', '_')}.txt"
                engine.save_trace(trace_filename)
                
            except ValueError as e:
                print(f"[ERROR]  Error al parsear la consulta: {e}")
                print("Formato esperado: Variable=Valor | Evidencia:Variable=Valor,...")
            except Exception as e:
                print(f"[ERROR]  Error al ejecutar la consulta: {e}")
                import traceback
                traceback.print_exc()
            
    except Exception as e:
        print(f"[ERROR]  Error al cargar la red: {e}")


def load_and_demonstrate_class_example():
    """Carga y demuestra el ejemplo dado en clase (cuando esté disponible)."""
    nodes_file = "data/class_example/nodes.csv"
    cpt_dir = "data/class_example"
    
    if not os.path.exists(nodes_file):
        print(f"\n[ERROR]  No se encontró el ejemplo de clase en: {nodes_file}")
        print("Por favor, añade los archivos CSV del ejemplo dado en clase.")
        print("\nEstructura esperada:")
        print(f"  {nodes_file}")
        print(f"  {cpt_dir}/cpt_*.csv")
        return
    
    print("\n" + "=" * 80)
    print("EJEMPLO DE CLASE")
    print("=" * 80)
    
    from src.example_loader import load_network_from_csvs
    network = load_network_from_csvs(nodes_file, cpt_dir)
    
    print_network_info(network)
    visualize_network(network, save_path="output/ejemplo_clase.png")
    
    engine = EnumerationInferenceEngine(network, trace_enabled=True)
    
    # Aquí puedes añadir las consultas del ejemplo de clase
    # result = engine.query('Variable', 'Valor', {'Evidencia': 'Valor'})


def main():
    """Función principal del programa."""
    print("=" * 80)
    print("PROYECTO 3: MOTOR DE INFERENCIA POR ENUMERACIÓN")
    print("REDES BAYESIANAS")
    print("=" * 80)
    
    # Crear directorio de salida si no existe
    os.makedirs("output", exist_ok=True)
    os.makedirs("data/class_example", exist_ok=True)
    os.makedirs("data/custom_example", exist_ok=True)
    
    # Menú principal
    while True:
        print("\n" + "=" * 80)
        print("MENÚ PRINCIPAL")
        print("=" * 80)
        print("1. Demostrar con red de ejemplo simple")
        print("2. Cargar y demostrar ejemplo de clase")
        print("3. Cargar red personalizada")
        print("4. Salir")
        print("=" * 80)
        
        choice = input("\nSelecciona una opción (1-4): ").strip()
        
        if choice == '1':
            demonstrate_sample_network()
        elif choice == '2':
            load_and_demonstrate_class_example()
        elif choice == '3':
            load_custom_network()
        elif choice == '4':
            print("\n¡Hasta luego!")
            break
        else:
            print("\n[ERROR]  Opción no válida. Por favor, selecciona 1-4.")


if __name__ == "__main__":
    main()

