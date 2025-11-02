"""
Motor de Inferencia por Enumeración para Redes Bayesianas.
Implementa el algoritmo de enumeración para calcular probabilidades condicionales.
"""

from typing import Dict, List, Tuple, Optional
from .bayesian_network import BayesianNetwork


class EnumerationInferenceEngine:
    """
    Motor de inferencia que usa enumeración para calcular P(X | evidence).
    """
    
    def __init__(self, network: BayesianNetwork, trace_enabled: bool = True):
        """
        Inicializa el motor de inferencia.
        
        Args:
            network: Red bayesiana
            trace_enabled: Si está habilitado, genera traza paso a paso
        """
        self.network = network
        self.trace_enabled = trace_enabled
        self.trace_lines = []
        
    def _log_trace(self, message: str):
        """Añade una línea a la traza."""
        if self.trace_enabled:
            self.trace_lines.append(message)
            print(message)
    
    def _enumerate_all(self, variables: List[str], e: Dict[str, str], depth: int = 0) -> float:
        """
        Enumera todas las posibles asignaciones de valores a las variables.
        
        Args:
            variables: Lista de variables a enumerar
            e: Evidence (valores observados)
            depth: Profundidad recursiva (para indentar la traza)
            
        Returns:
            Suma de las probabilidades de todas las asignaciones
        """
        indent = "  " * depth
        
        if not variables:
            return 1.0
        
        Y = variables[0]
        rest = variables[1:]
        
        if Y in e:
            # Si Y está en la evidencia, usar su valor
            prob = self._get_probability(Y, e[Y], e)
            self._log_trace(f"{indent}P({Y}={e[Y]}) = {prob:.6f}")
            result = prob * self._enumerate_all(rest, e, depth + 1)
            return result
        else:
            # Si Y no está en la evidencia, sumar sobre todos sus valores
            parents = self.network.get_parents(Y)
            cpt = self.network.cpt[Y]
            
            # Obtener valores únicos de Y desde la CPT
            if self.network.is_leaf(Y) and not parents:
                # Nodo raíz
                y_values = cpt.iloc[:, 0].unique().tolist()
            else:
                # Nodo con padres
                y_values = cpt[Y].unique().tolist()
            
            self._log_trace(f"{indent}Sum_{Y} P({Y}) * ...")
            total = 0.0
            for y_val in y_values:
                prob = self._get_probability(Y, y_val, e)
                e_new = e.copy()
                e_new[Y] = y_val
                self._log_trace(f"{indent}  P({Y}={y_val}) = {prob:.6f}")
                recursive_result = self._enumerate_all(rest, e_new, depth + 1)
                total += prob * recursive_result
            
            return total
    
    def _get_probability(self, node: str, value: str, e: Dict[str, str]) -> float:
        """
        Obtiene la probabilidad P(node=value | valores de padres en e).
        
        Args:
            node: Nombre del nodo
            value: Valor del nodo
            e: Evidence (puede contener valores de los padres)
            
        Returns:
            Probabilidad condicional
        """
        parents = self.network.get_parents(node)
        parent_values = {}
        
        for parent in parents:
            if parent in e:
                parent_values[parent] = e[parent]
        
        return self.network.get_probability(node, value, parent_values)
    
    def query(self, query_var: str, query_val: str, 
              evidence: Dict[str, str] = None) -> float:
        """
        Calcula P(query_var=query_val | evidence).
        
        Args:
            query_var: Variable de consulta
            query_val: Valor de la variable de consulta
            evidence: Evidencia (valores observados)
            
        Returns:
            Probabilidad condicional
        """
        if evidence is None:
            evidence = {}
        
        self.trace_lines = []
        self._log_trace("=" * 80)
        self._log_trace(f"CONSULTA: P({query_var}={query_val} | {evidence})")
        self._log_trace("=" * 80)
        
        # Obtener todas las variables en orden topológico
        all_vars = self.network.topological_order()
        
        # Variables ocultas (todas excepto la consulta y la evidencia)
        hidden_vars = [v for v in all_vars if v != query_var and v not in evidence]
        
        self._log_trace(f"\nVariables en la red: {all_vars}")
        self._log_trace(f"Variable de consulta: {query_var} = {query_val}")
        self._log_trace(f"Evidencia: {evidence}")
        self._log_trace(f"Variables ocultas: {hidden_vars}\n")
        
        # Calcular numerador: P(query_var=query_val, evidence)
        self._log_trace("--- CÁLCULO DEL NUMERADOR ---")
        e_with_query = evidence.copy()
        e_with_query[query_var] = query_val
        numerator = self._enumerate_all(all_vars, e_with_query)
        self._log_trace(f"\nNumerador = {numerator:.6f}")
        
        # Calcular denominador: P(evidence)
        self._log_trace("\n--- CÁLCULO DEL DENOMINADOR ---")
        denominator = self._enumerate_all(all_vars, evidence)
        self._log_trace(f"\nDenominador = {denominator:.6f}")
        
        # Probabilidad final
        if denominator == 0:
            result = 0.0
            self._log_trace("\n[WARNING] Denominador es 0")
        else:
            result = numerator / denominator
        
        self._log_trace(f"\n{'='*80}")
        self._log_trace(f"RESULTADO: {result:.6f}")
        self._log_trace("=" * 80)
        
        return result
    
    def get_trace(self) -> List[str]:
        """Retorna las líneas de la traza generada."""
        return self.trace_lines.copy()
    
    def save_trace(self, filename: str):
        """Guarda la traza en un archivo de texto."""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(self.trace_lines))
        print(f"\nTraza guardada en: {filename}")

