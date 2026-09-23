# Regla de Estilo: Capitalización de Títulos en Español (Sentence Case)

## 1. Principio Fundamental
En español, a diferencia del inglés o el alemán, los títulos y subtítulos no capitalizan cada sustantivo o adjetivo. Se debe usar estrictamente **estilo oración** (*sentence case*): únicamente la primera letra de la frase va en mayúscula, además de los nombres propios y siglas.

- **INCORRECTO (Title Case / Estilo inglés):**
  - `\section{Derivada de una Función en un Punto}`
  - `\chapter{Números Reales}`
  - `\section{Polinomios y Fracciones Algebraicas}`
  - `\section{Ejercicios Propuestos}`
  - `\begin{definicion}[Composición de Funciones]`
  - `\begin{teorema}[Teorema del Seno]`

- **CORRECTO (Sentence Case / Estilo español):**
  - `\section{Derivada de una función en un punto}`
  - `\chapter{Números reales}`
  - `\section{Polinomios y fracciones algebraicas}`
  - `\section{Ejercicios propuestos}`
  - `\begin{definicion}[Composición de funciones]`
  - `\begin{teorema}[Teorema del seno]`

## 2. Ámbito de Aplicación
Esta regla aplica obligatoriamente a:
1. `\part{...}`
2. `\chapter{...}`
3. `\section{...}`
4. `\subsection{...}`
5. `\subsubsection{...}`
6. Títulos de entornos de `tcolorbox`:
   - `\begin{definicion}[...]`
   - `\begin{teorema}[...]`
   - `\begin{ejemplo}{...}[...]`
   - `\begin{observacion}{...}[...]`
7. Encabezados de tablas, figuras y títulos de actividades.

## 3. Excepciones Permitidas (Mayúsculas Obligatorias)
Se mantiene la mayúscula inicial únicamente en:
1. **Nombres propios de matemáticos o científicos**:
   - Gauss (ej. *Método de Gauss*)
   - Euler (ej. *Identidad de Euler*)
   - Cauchy y Weierstrass (ej. *Definición rigurosa de Cauchy-Weierstrass*)
   - Leibniz (ej. *Notación de Leibniz*)
   - L'Hôpital (ej. *Regla de L'Hôpital*)
   - Newton, Pitágoras, Ruffini, Tartaglia, Cardano, Descartes.
2. **Símbolos y expresiones matemáticas**:
   - Ejes coordenados: `$OX$`, `$OY$`.
   - Conjuntos numéricos: `$\mathbb{R}$`, `$\mathbb{C}$`.
   - Funciones y polinomios con letras mayúsculas: `$P(x)/Q(x)$`.
3. **Texto tras punto y seguido**:
   - Ejemplo: *Lugares geométricos en el plano. Cónicas*.
