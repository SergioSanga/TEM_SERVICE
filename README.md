# TEM - SERVICE

En este trabajo creamos un prorgama de Control de Temperatura para un Sistema (un servidor). El proyecto permite aplicar de forma práctica varios temas del curso de Cálculo II.
La idea principal es modelar la temperatura ($T$) en función de dos variables de control ($x$ y $y$), y usar el cálculo para tomar decisiones de control.

## Objetivo del programa 

Crear una interfaz sencilla donde el usuario debe mantener la temperatura del sistema ($T$) dentro de un rango operativo seguro (un límite definido), ajustando los valores de dos variables de entrada.

## Proceso de control de temperatura

El proceso de toma de decisiones sería el siguiente:
* El usuario ve la Temperatura Actual ($T$)
* El usuario consulta las Sensibilidades ($T_x, T_y$).
* El usuario prueba valores de $\Delta x$ y $\Delta y$ en el panel de Pronóstico.
* El usuario ve la Nueva Temperatura Pronosticada ($T_{\text{nuevo}}\approx T_0 + \Delta T$). 
* Si el pronóstico es bueno, el usuario hace el cambio real en los sliders de Carga ($x$) y Ventilador ($y$). Esto reinicia el ciclo.

## Aplicacion matematica en el proyecto
El programa debe usar los siguientes conceptos para guiar al jugador y calcular resultados:

* Derivadas Parciales: Calcular $\frac{\partial T}{\partial C}$, $\frac{\partial T}{\partial R}$ y $\frac{\partial T}{\partial V}$ para entender la sensibilidad del sistema a cada componente.
* Optimización: Encontrar los puntos críticos donde $\nabla T = \mathbf{0}$ (la temperatura mínima eficiente).
* Plano Tangente: Usar la función de dos variables para predecir el cambio total de temperatura ($\Delta T$) al variar simultáneamente la carga  y el ventilador.
$$\Delta T \approx T_x(x_0, y_0) \Delta x + T_y(x_0, y_0) \Delta y$$

## Ecuación definida

$$T(X, Y) = \mathbf{5X^2 - 10Y + 35}$$

Donde:

$x$ = Carga de Procesamiento (o Nivel de Producción)

$y$ = Velocidad del Ventilador (o Capacidad de Enfriamiento)

$T$ = Temperatura resultante
## Desafio para el jugador

* Punto de Partida: Si el sistema está inactivo ($C=0$) y el ventilador está apagado ($V=0$), la temperatura es $T(0, 0) = 35^\circ \text{C}$. (Normal).
* Zona Crítica: Se establece el umbral de falla en $T > 60^\circ \text{C}$.
* Decisión Rápida: La carga ($C$) calienta el sistema cuadráticamente, haciendo que el riesgo aumente exponencialmente. 
* El jugador deberá usar el ventilador ($V$), que tiene un efecto lineal ($10^\circ \text{C}$ por nivel de ventilador), para contrarrestar el calentamiento.
* El jugador tendrá que usar las derivadas parciales para encontrar la combinación $(C, V)$ que les da la temperatura deseada justo en el límite de falla (por ejemplo, $T=60$).








