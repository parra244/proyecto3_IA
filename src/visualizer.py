"""
Visualización de Redes Bayesianas usando matplotlib y networkx.
"""

import matplotlib.pyplot as plt
import networkx as nx
from typing import Optional
from .bayesian_network import BayesianNetwork


def visualize_network(network: BayesianNetwork, save_path: Optional[str] = None,
                     layout_algorithm='hierarchical'):
    """
    Visualiza la red bayesiana como un grafo dirigido.
    
    Args:
        network: Red bayesiana a visualizar
        save_path: Ruta donde guardar la imagen (opcional)
        layout_algorithm: Algoritmo de layout ('hierarchical' o 'spring')
    """
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Configurar el layout
    if layout_algorithm == 'hierarchical':
        try:
            pos = nx.nx_agraph.graphviz_layout(network.graph, prog='dot')
        except:
            print("[INFO] Graphviz no disponible. Usando layout spring.")
            pos = nx.spring_layout(network.graph, k=2, iterations=50)
    else:
        pos = nx.spring_layout(network.graph, k=2, iterations=50)
    
    # Dibujar nodos
    nx.draw_networkx_nodes(network.graph, pos, node_color='lightblue',
                          node_size=2000, alpha=0.9, ax=ax)
    
    # Dibujar etiquetas de nodos
    nx.draw_networkx_labels(network.graph, pos, font_size=12,
                           font_weight='bold', ax=ax)
    
    # Dibujar aristas
    nx.draw_networkx_edges(network.graph, pos, edge_color='gray',
                          arrows=True, arrowsize=20, width=2,
                          connectionstyle='arc3,rad=0.1', ax=ax)
    
    # Añadir información sobre padres
    for node in network.get_nodes():
        parents = network.get_parents(node)
        if parents:
            # Dibujar un pequeño badge con el número de padres
            x, y = pos[node]
            ax.text(x, y - 0.15, f"[{len(parents)} padres]",
                   ha='center', va='top', fontsize=8, color='darkblue')
    
    ax.set_title("Red Bayesiana", fontsize=16, fontweight='bold', pad=20)
    ax.axis('off')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Gráfico guardado en: {save_path}")
    
    plt.show()


def print_network_info(network: BayesianNetwork):
    """
    Imprime información detallada sobre la red bayesiana.
    
    Args:
        network: Red bayesiana
    """
    print("=" * 80)
    print("INFORMACIÓN DE LA RED BAYESIANA")
    print("=" * 80)
    
    nodes = network.get_nodes()
    print(f"\nNúmero de nodos: {len(nodes)}")
    print(f"Nodos: {', '.join(nodes)}")
    
    print(f"\nOrden topológico: {' -> '.join(network.topological_order())}")
    
    print("\nRelaciones de dependencia:")
    print("-" * 80)
    for node in nodes:
        parents = network.get_parents(node)
        children = network.get_children(node)
        
        if parents:
            print(f"{node}:")
            print(f"  Padres: {', '.join(parents)}")
        if children:
            print(f"  Hijos: {', '.join(children)}")
        if not parents and not children:
            print(f"{node}: (nodo aislado)")
    
    print("\n" + "=" * 80)
    
    # Mostrar información de las CPTs
    print("\nTABLAS DE PROBABILIDAD CONDICIONAL (CPT)")
    print("=" * 80)
    for node in nodes:
        print(f"\nNodo: {node}")
        print("-" * 80)
        print(network.cpt[node].to_string(index=False))
    
    print("\n" + "=" * 80)

