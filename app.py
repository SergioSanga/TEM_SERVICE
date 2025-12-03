from sympy import symbols, diff
import numpy as np

# =================================================================
# 1. DEFINICIÓN SIMBÓLICA (SymPy)
# Se ejecuta una sola vez al inicio del programa.
# =================================================================

# 1.1 Variables Simbólicas
x_sym, y_sym = symbols('x y')

# 1.2 Función de Temperatura (Si quieren la podemos complejizar, y hacer una funcion por tramos)
T_sym = 5 * x_sym**2 - 10 * y_sym + 35

# 1.3 Derivadas Parciales (Fórmulas)
Tx_sym = diff(T_sym, x_sym)  # Fórmula: 10*x
Ty_sym = diff(T_sym, y_sym)  # Fórmula: -10

def get_temperatura_actual(carga_x, ventilador_y):
    """Calcula la temperatura T(x, y) en °C."""
    # Usamos la definición numérica (más rápido que SymPy para un solo cálculo)
    T_actual = 5 * (carga_x**2) - 10 * ventilador_y + 35
    return T_actual

#ejemplo
T_actual = get_temperatura_actual(3,1) # Resultado: 70.0
print(f'Temperatura actual: {T_actual} °C')

def get_sensibilidad_carga(carga_x):
    """Calcula el valor de la derivada parcial Tx en el punto x."""
    # Tx_sym es la fórmula '10*x'. Aquí solo evaluamos numéricamente.
    # Usamos subs() de SymPy o evaluamos directamente, si es simple:
    Tx_valor = 10 * carga_x 
    return Tx_valor

def get_sensibilidad_ventilador():
    """Calcula el valor de la derivada parcial Ty. Es constante (-10)."""
    # Ty_sym es la fórmula '-10'.
    return -10 

# Ejemplo:
Tx_sens = get_sensibilidad_carga(carga_x=3) # Resultado: 30
Ty_sens = get_sensibilidad_ventilador() # Resultado: -10

print(f'Sensibilidad de carga: {Tx_sens} °C - Sensibilidad de ventilador: {Ty_sens} °C')

def get_pronostico_temperatura(x0, y0, delta_x, delta_y):
    """
    Usa el Plano Tangente (aproximación lineal) para pronosticar la T final.
    """
    
    # 1. Obtener los componentes del Plano Tangente en el punto (x0, y0)
    Tx_valor = get_sensibilidad_carga(x0)
    Ty_valor = get_sensibilidad_ventilador()
    
    # 2. Calcular la Temperatura Inicial T(x0, y0)
    T_inicial = get_temperatura_actual(x0, y0)
    
    # 3. Calcular el cambio de T aproximado (diferencial)
    # Delta T ≈ Tx * Delta x + Ty * Delta y
    delta_T_aprox = (Tx_valor * delta_x) + (Ty_valor * delta_y)
    
    # 4. Calcular la Temperatura Nueva Aproximada
    T_nuevo_aprox = T_inicial + delta_T_aprox
    
    return T_nuevo_aprox, delta_T_aprox

# Ejemplo: T(3, 1) = 70.0. Cambio: Δx=0.1, Δy=0.5
T_predicha, cambio = get_pronostico_temperatura(3, 1, 0.1, 0.5) 
# Resultado: T_predicha ≈ 70.0 + (30*0.1) + (-10*0.5) = 70 + 3 - 5 = 68.0

print(f'Temperatura predicha: {T_predicha}')


