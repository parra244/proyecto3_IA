"""
Cargador de ejemplos de Redes Bayesianas desde archivos CSV.
"""

import pandas as pd
import os
from typing import Dict
from .bayesian_network import BayesianNetwork


def load_network_from_csvs(nodes_file: str, cpt_dir: str) -> BayesianNetwork:
    """
    Carga una red bayesiana desde archivos CSV.
    
    Args:
        nodes_file: Ruta al archivo CSV con la definición de nodos y dependencias
        cpt_dir: Directorio con los archivos de CPT (Condicional Probability Tables)
        
    Returns:
        Red bayesiana cargada
    """
    network = BayesianNetwork()
    
    # Leer archivo de nodos
    nodes_df = pd.read_csv(nodes_file)
    
    # Añadir nodos y sus padres
    for _, row in nodes_df.iterrows():
        node = row['Node']
        parents_str = row.get('Parents', '')
        
        # Parsear padres (separados por coma)
        parents = []
        if pd.notna(parents_str) and parents_str.strip():
            parents = [p.strip() for p in str(parents_str).split(',')]
        
        network.add_node(node, parents)
    
    # Cargar CPTs de cada nodo
    for node in network.get_nodes():
        cpt_file = os.path.join(cpt_dir, f"cpt_{node}.csv")
        
        if os.path.exists(cpt_file):
            cpt_df = pd.read_csv(cpt_file)
            network.add_cpt(node, cpt_df)
        else:
            raise FileNotFoundError(f"No se encontró el archivo CPT para {node}: {cpt_file}")
    
    return network


def create_sample_network() -> BayesianNetwork:
    """
    Crea una red bayesiana de ejemplo simple para pruebas.
    
    Returns:
        Red bayesiana de ejemplo
    """
    network = BayesianNetwork()
    
    # Ejemplo simple: lluvia -> césped mojado
    network.add_node('Rain')
    network.add_cpt('Rain', pd.DataFrame({
        'Rain': ['True', 'False'],
        'P': [0.2, 0.8]
    }))
    
    network.add_node('Sprinkler', parents=['Rain'])
    network.add_cpt('Sprinkler', pd.DataFrame({
        'Rain': ['True', 'True', 'False', 'False'],
        'Sprinkler': ['True', 'False', 'True', 'False'],
        'P': [0.01, 0.99, 0.4, 0.6]
    }))
    
    network.add_node('GrassWet', parents=['Rain', 'Sprinkler'])
    network.add_cpt('GrassWet', pd.DataFrame({
        'Rain': ['True', 'True', 'True', 'True', 
                 'False', 'False', 'False', 'False'],
        'Sprinkler': ['True', 'True', 'False', 'False', 
                      'True', 'True', 'False', 'False'],
        'GrassWet': ['True', 'False', 'True', 'False', 
                     'True', 'False', 'True', 'False'],
        'P': [0.99, 0.01, 0.8, 0.2, 0.9, 0.1, 0.0, 1.0]
    }))
    
    return network

