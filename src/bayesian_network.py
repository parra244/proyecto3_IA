"""
Red Bayesiana: Implementación de un grafo acíclico dirigido (DAG)
con tablas de probabilidad condicional (CPT).
"""

import pandas as pd
import networkx as nx
from typing import Dict, List, Tuple, Optional


class BayesianNetwork:
    """Representa una red bayesiana con sus nodos, aristas y probabilidades."""
    
    def __init__(self):
        """Inicializa una red bayesiana vacía."""
        self.graph = nx.DiGraph()
        self.cpt = {}  # Condicional Probability Tables
        
    def add_node(self, node: str, parents: List[str] = None):
        """
        Añade un nodo a la red.
        
        Args:
            node: Nombre del nodo
            parents: Lista de nodos padres (predecesores)
        """
        if parents is None:
            parents = []
            
        self.graph.add_node(node, parents=parents)
        
        # Añadir aristas desde los padres hacia el nodo
        for parent in parents:
            if not self.graph.has_edge(parent, node):
                self.graph.add_edge(parent, node)
    
    def add_cpt(self, node: str, probabilities: pd.DataFrame):
        """
        Añade la tabla de probabilidad condicional (CPT) para un nodo.
        
        Args:
            node: Nombre del nodo
            probabilities: DataFrame con las probabilidades condicionales
        """
        if node not in self.graph.nodes():
            raise ValueError(f"El nodo {node} no existe en la red")
            
        self.cpt[node] = probabilities
    
    def get_parents(self, node: str) -> List[str]:
        """Retorna los padres de un nodo."""
        return list(self.graph.predecessors(node))
    
    def get_children(self, node: str) -> List[str]:
        """Retorna los hijos de un nodo."""
        return list(self.graph.successors(node))
    
    def get_probability(self, node: str, value: str, 
                       parent_values: Dict[str, str] = None) -> float:
        """
        Obtiene la probabilidad P(node=value | parent_values).
        
        Args:
            node: Nombre del nodo
            value: Valor del nodo
            parent_values: Diccionario con los valores de los padres
            
        Returns:
            Probabilidad condicional
        """
        if parent_values is None:
            parent_values = {}
            
        if node not in self.cpt:
            raise ValueError(f"No hay CPT definida para el nodo {node}")
        
        cpt = self.cpt[node]
        
        # Si no tiene padres, devolver probabilidad marginal
        parents = self.get_parents(node)
        if not parents:
            # Buscar en la primera columna (valores del nodo)
            first_col = cpt.columns[0]
            prob_row = cpt[cpt[first_col] == value]
            
            if prob_row.empty:
                raise ValueError(f"No se encontró el valor {value} para {node}")
            
            # Obtener la última columna (debería ser P)
            prob_col = cpt.columns[-1]
            return float(prob_row[prob_col].values[0])
        
        # Si tiene padres, buscar en la CPT con las condiciones
        for idx, row in cpt.iterrows():
            # Verificar si los valores de los padres coinciden
            match = True
            for parent in parents:
                if row[parent] != parent_values[parent]:
                    match = False
                    break
            
            if match and row[node] == value:
                return float(row['P'])
        
        raise ValueError(f"No se encontró la probabilidad para {node}={value} "
                        f"dados {parent_values}")
    
    def topological_order(self) -> List[str]:
        """
        Retorna el orden topológico de los nodos.
        Útil para el algoritmo de enumeración.
        """
        return list(nx.topological_sort(self.graph))
    
    def get_nodes(self) -> List[str]:
        """Retorna todos los nodos de la red."""
        return list(self.graph.nodes())
    
    def is_leaf(self, node: str) -> bool:
        """Verifica si un nodo es hoja (sin hijos)."""
        return len(list(self.graph.successors(node))) == 0

