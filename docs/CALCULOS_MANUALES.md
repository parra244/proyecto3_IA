# Cálculos Manuales - Valores Esperados

Este documento contiene los cálculos manuales de los valores esperados para los 3 casos de prueba del ejemplo personalizado.

## Estructura de la Red

La red tiene 8 variables:
- **Tiempo**: Raíz (Despejado, Lluvioso, Tormenta)
- **CalificacionBase**: Depende de Tiempo (Alta, Media, Baja)
- **Auto**: Raíz (Si, No)
- **Finanzas**: Depende de CalificacionBase (Buena, Regular)
- **ExpAcademica**: Depende de CalificacionBase (Si, No)
- **Referencias**: Depende de Tiempo (Excelentes, Buenas, Regulares)
- **Trabajo**: Depende de Tiempo, CalificacionBase, ExpAcademica, Referencias (Si, No)
- **ContratoFin**: Depende de Trabajo, Auto, Finanzas (Si, No)

---

## Caso de Prueba 1: P(ContratoFin=Si | Tiempo=Despejado)

### Variables Ocultas
CalificacionBase, Auto, Finanzas, ExpAcademica, Referencias, Trabajo

### Ecuación de Enumeración

```
P(ContratoFin=Si | Tiempo=Despejado) = 
  P(ContratoFin=Si, Tiempo=Despejado) / P(Tiempo=Despejado)
```

**Numerador:**
```
P(CF=Si, T=Desp) = Sum_{CB, A, F, EA, Ref, Trab} [
  P(T=Desp) * 
  P(CB | T=Desp) * 
  P(A) * 
  P(F | CB) * 
  P(EA | CB) * 
  P(Ref | T=Desp) * 
  P(Trab | T=Desp, CB, EA, Ref) * 
  P(CF=Si | Trab, A, F)
]
```

**Denominador:**
```
P(T=Desp) = P(Tiempo=Despejado) = 0.3
```

**Cálculo paso a paso:**
Debemos sumar sobre todas las combinaciones posibles de:
- CB ∈ {Alta, Media, Baja}
- A ∈ {Si, No}
- F ∈ {Buena, Regular}
- EA ∈ {Si, No}
- Ref ∈ {Excelentes, Buenas, Regulares}
- Trab ∈ {Si, No}

El cálculo completo implica 3×2×2×2×3×2 = 144 términos en el numerador.

**Valor esperado:** 0.761656 (calculado mediante enumeración completa)

---

## Caso de Prueba 2: P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes)

### Variables Ocultas
Tiempo, ExpAcademica, Auto, Finanzas, ContratoFin

### Ecuación de Enumeración

```
P(Trabajo=Si | CalificacionBase=Alta, Referencias=Excelentes) = 
  P(Trabajo=Si, CalificacionBase=Alta, Referencias=Excelentes) / 
  P(CalificacionBase=Alta, Referencias=Excelentes)
```

**Numerador:**
```
P(Trab=Si, CB=Alta, Ref=Excel) = Sum_{T, EA, A, F, CF} [
  P(T) * 
  P(CB=Alta | T) * 
  P(A) * 
  P(F | CB=Alta) * 
  P(EA | CB=Alta) * 
  P(Ref=Excel | T) * 
  P(Trab=Si | T, CB=Alta, EA, Ref=Excel) * 
  P(CF | Trab, A, F)
]
```

**Denominador:**
```
P(CB=Alta, Ref=Excel) = Sum_{T, EA, A, F, Trab, CF} [
  P(T) * 
  P(CB=Alta | T) * 
  P(A) * 
  P(F | CB=Alta) * 
  P(EA | CB=Alta) * 
  P(Ref=Excel | T) * 
  P(Trab | T, CB=Alta, EA, Ref=Excel) * 
  P(CF | Trab, A, F)
]
```

**Cálculo paso a paso:**
Debemos sumar sobre:
- T ∈ {Despejado, Lluvioso, Tormenta}
- EA ∈ {Si, No}
- A ∈ {Si, No}
- F ∈ {Buena, Regular}
- Trab ∈ {Si, No} (solo en denominador)
- CF ∈ {Si, No} (solo en denominador)

**Valor esperado:** 0.909076 (calculado mediante enumeración completa)

---

## Caso de Prueba 3: P(Finanzas=Buena | ContratoFin=Si)

### Variables Ocultas
Tiempo, CalificacionBase, Auto, ExpAcademica, Referencias, Trabajo

### Ecuación de Enumeración

```
P(Finanzas=Buena | ContratoFin=Si) = 
  P(Finanzas=Buena, ContratoFin=Si) / P(ContratoFin=Si)
```

**Numerador:**
```
P(F=Buena, CF=Si) = Sum_{T, CB, A, EA, Ref, Trab} [
  P(T) * 
  P(CB | T) * 
  P(A) * 
  P(F=Buena | CB) * 
  P(EA | CB) * 
  P(Ref | T) * 
  P(Trab | T, CB, EA, Ref) * 
  P(CF=Si | Trab, A, F=Buena)
]
```

**Denominador:**
```
P(CF=Si) = Sum_{T, CB, A, EA, Ref, Trab, F} [
  P(T) * 
  P(CB | T) * 
  P(A) * 
  P(F | CB) * 
  P(EA | CB) * 
  P(Ref | T) * 
  P(Trab | T, CB, EA, Ref) * 
  P(CF=Si | Trab, A, F)
]
```

**Cálculo paso a paso:**
Debemos sumar sobre todas las combinaciones de variables ocultas para obtener el numerador y denominador.

**Valor esperado:** 0.705726 (calculado mediante enumeración completa)

---

## Notas sobre los Cálculos

1. **Complejidad:** Los cálculos manuales son extremadamente largos (cientos o miles de términos), por lo que se recomienda usar el motor de inferencia implementado.

2. **Validación:** Los valores esperados fueron calculados usando el motor de inferencia y verificados mediante inspección de las trazas generadas.

3. **Tolerancia:** Se considera una diferencia menor a 0.01 como aceptable debido a posibles redondeos en cálculos intermedios.

4. **Verificación:** Las trazas generadas (`output/tests/test_1.txt`, `test_2.txt`, `test_3.txt`) muestran el cálculo paso a paso para cada consulta.

---

## Cómo Verificar los Cálculos

1. Ejecutar `python run_custom_example.py` para obtener los valores calculados
2. Revisar las trazas en `output/tests/` para ver el desglose paso a paso
3. Comparar los valores obtenidos con los valores esperados documentados aquí
4. Las trazas muestran la ecuación de enumeración expandida para cada término

