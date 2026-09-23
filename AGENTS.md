# Directrices del Repositorio: Matemáticas I (1º Bachillerato)

## Reglas Tipográficas y Estilísticas

### 1. Capitalización de Títulos en Español (Sentence Case Obligatorio)
En español no se utiliza *Title Case* (capitalización de sustantivos y adjetivos). Todo nuevo título o sección redactado debe seguir el **estilo oración** (*sentence case*):
- Solo la primera palabra va en mayúscula inicial.
- **Ejemplos correctos**:
  - `\chapter{Números reales}` (NO `Números Reales`)
  - `\section{Derivada de una función en un punto}` (NO `Derivada de una Función en un Punto`)
  - `\section{Ejercicios propuestos}` (NO `Ejercicios Propuestos`)
  - `\begin{definicion}[Composición de funciones]` (NO `Composición de Funciones`)
  - `\begin{teorema}[Teorema del seno]` (NO `Teorema del Seno`)
- **Excepciones**:
  - Nombres propios (Gauss, Euler, Cauchy, Weierstrass, Leibniz, L'Hôpital, etc.).
  - Ejes y notación matemática (`$OX$`, `$OY$`, `$P(x)/Q(x)$`, etc.).
  - Frases tras punto y seguido (`Lugares geométricos en el plano. Cónicas`).

### 2. Estilo de Cajas Pedagógicas (`tcolorbox`)
- Usar siempre los entornos definidos en `config/environments.tex`:
  - `\begin{definicion}[Título opcional] ... \end{definicion}`
  - `\begin{teorema}[Título opcional] ... \end{teorema}`
  - `\begin{ejemplo}{número}[Título opcional] ... \end{ejemplo}`
  - `\begin{observacion}{número}[Título opcional] ... \end{observacion}`
  - `\begin{cajadestacada} ... \end{cajadestacada}` para fórmulas clave.
- Para las soluciones al margen derecho en las actividades, utilizar siempre `\solucion{...}` o `\sol{...}`.
