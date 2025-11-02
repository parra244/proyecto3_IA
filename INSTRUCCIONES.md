
# Instrucciones de Uso - Proyecto 3

## Instalación

1. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Cómo Ejecutar los Ejemplos

El proyecto incluye tres ejemplos diferentes:

### 1. Ejemplo Simple (Rain, Sprinkler, GrassWet)

**Opción A: Desde el menú interactivo**
```bash
python main.py
```
Luego selecciona la opción `1` para "Demostrar con red de ejemplo simple".

**Opción B: Directamente desde código**
El ejemplo simple se crea en `src/example_loader.py` usando `create_sample_network()`.

**Archivos generados:**
- `output/ejemplo_simple.png` - Gráfico de la red
- `output/consulta_1.txt`, `consulta_2.txt`, `consulta_3.txt` - Trazas de consultas

---

### 2. Ejemplo de Clase (Rain, Maintenance, Train, Appointment)

**Opción A: Desde el menú interactivo**
```bash
python main.py
```
Luego selecciona la opción `2` para "Cargar y demostrar ejemplo de clase".

**Opción B: Script directo**
```bash
python run_class_example.py
```

**Archivos requeridos en `data/class_example/`:**
- `nodes.csv`
- `cpt_Rain.csv`
- `cpt_Maintenance.csv`
- `cpt_Train.csv`
- `cpt_Appointment.csv`

**Archivos generados:**
- `output/ejemplo_clase.png` - Gráfico de la red
- `output/tests/clase_attend.txt` - Traza para P(attend|light^no)
- `output/tests/clase_miss.txt` - Traza para P(miss|light^no)

**Consulta ejecutada:**
- P(Appointment=attend | Rain=light, Maintenance=no) = 0.81
- P(Appointment=miss | Rain=light, Maintenance=no) = 0.19

---

### 3. Ejemplo Personalizado (Sistema de Contratación Laboral - 8 nodos)

**Opción A: Script directo**
```bash
python run_custom_example.py
```

**Opción B: Desde el menú interactivo**
```bash
python main.py
```
Luego selecciona la opción `3` para "Cargar red personalizada".

Cuando te pida las rutas, introduce:
- Archivo nodes.csv: `data/custom_example/nodes.csv`
- Directorio CPT: `data/custom_example`

**Archivos requeridos en `data/custom_example/`:**
- `nodes.csv`
- `cpt_Tiempo.csv`
- `cpt_CalificacionBase.csv`
- `cpt_Auto.csv`
- `cpt_Finanzas.csv`
- `cpt_ExpAcademica.csv`
- `cpt_Referencias.csv`
- `cpt_Trabajo.csv`
- `cpt_ContratoFin.csv`

**Archivos generados:**
- `output/ejemplo_personalizado.png` - Gráfico de la red
- `output/tests/test_1.txt` - Traza del caso de prueba 1
- `output/tests/test_2.txt` - Traza del caso de prueba 2
- `output/tests/test_3.txt` - Traza del caso de prueba 3

**Consultas ejecutadas (3 casos de prueba con diferentes variables ocultas):**
1. P(ContratoFin=Si | Tiempo=Despejado) = 0.761656
2. P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes) = 0.909076
3. P(Finanzas=Buena | ContratoFin=Si) = 0.705726

---

### 4. Pruebas Unitarias

Para ejecutar los casos de prueba básicos:

```bash
python tests/test_cases.py
```

O para una prueba rápida:

```bash
python test_quick.py
```

## Estructura de Archivos CSV

### Archivo nodes.csv

Define los nodos y sus dependencias:

```csv
Node,Parents
Rain,
Sprinkler,Rain
GrassWet,"Rain,Sprinkler"
```

**Formato:**
- `Node`: Nombre del nodo
- `Parents`: Nodos padre separados por comas (vacío si es raíz)
- **Importante:** Si un nodo tiene múltiples padres, deben ir entre comillas: `"Padre1,Padre2"`

### Archivos CPT (cpt_NombreNodo.csv)

Define las tablas de probabilidad condicional.

**Nodo sin padres (raíz):**
```csv
Rain,P
none,0.7
light,0.2
heavy,0.1
```

**Nodo con 1 padre:**
```csv
Rain,Sprinkler,P
True,True,0.01
True,False,0.99
False,True,0.4
False,False,0.6
```

**Nodo con múltiples padres:**
```csv
Rain,Sprinkler,GrassWet,P
True,True,True,0.99
True,True,False,0.01
True,False,True,0.8
True,False,False,0.2
False,True,True,0.9
False,True,False,0.1
False,False,True,0.0
False,False,False,1.0
```

**Importante:** Las filas deben incluir TODAS las combinaciones posibles de valores de los padres y del nodo.

## Ejecutar Consultas Programáticamente

```python
from src.bayesian_network import BayesianNetwork
from src.inference_engine import EnumerationInferenceEngine
from src.example_loader import load_network_from_csvs

# Cargar red
network = load_network_from_csvs("data/ejemplo/nodes.csv", "data/ejemplo/")

# Crear motor
engine = EnumerationInferenceEngine(network, trace_enabled=True)

# Hacer consulta
result = engine.query('Variable', 'Valor', {'Evidencia': 'Valor'})

# Guardar traza
engine.save_trace("output/traza.txt")
```

## Generación de Trazas

Cada consulta genera automáticamente:
1. **Salida en consola**: Paso a paso del cálculo
2. **Archivo de texto**: Guardado en `output/` o `output/tests/`

La traza incluye:
- Variables de la red
- Variable de consulta
- Evidencia
- Variables ocultas
- Ecuación de enumeración expandida
- Numerador y denominador
- Resultado final

## Visualización

```python
from src.visualizer import visualize_network, print_network_info

# Mostrar información
print_network_info(network)

# Mostrar gráfico
visualize_network(network, save_path="output/red.png")
```

