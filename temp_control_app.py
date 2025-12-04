import streamlit as st
import numpy as np
import plotly.graph_objects as go
from sympy import symbols, diff

# =================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =================================================================
st.set_page_config(
    page_title="TEM-SERVICE: Control de Temperatura",
    page_icon="🌡️",
    layout="wide"
)

# =================================================================
# DEFINICIÓN SIMBÓLICA (SymPy)
# =================================================================
x_sym, y_sym = symbols('x y')
T_sym = 5 * x_sym**2 + 5*y_sym**2 - 20*x_sym - 20*y_sym + 80
Tx_sym = diff(T_sym, x_sym)
Ty_sym = diff(T_sym, y_sym)

# =================================================================
# FUNCIONES DEL BACKEND
# =================================================================

def get_temperatura_actual(carga_x, ventilador_y):
    """Calcula la temperatura T(x, y) en °C."""
    T_actual = 5 * (carga_x**2) + 5 * (ventilador_y**2) - 20 * carga_x - 20 * ventilador_y + 80
    return T_actual

def get_sensibilidad_carga(carga_x):
    """Calcula el valor de la derivada parcial Tx en el punto x."""
    Tx_valor = 10 * carga_x - 20
    return Tx_valor

def get_sensibilidad_ventilador(ventilador_y):
    """Calcula el valor de la derivada parcial Ty."""
    Ty_valor = 10 * ventilador_y - 20
    return Ty_valor

def get_pronostico_temperatura(x0, y0, delta_x, delta_y):
    """
    Usa el Plano Tangente (aproximación lineal) para pronosticar la T final.
    """
    Tx_valor = get_sensibilidad_carga(x0)
    Ty_valor = get_sensibilidad_ventilador(y0)
    T_inicial = get_temperatura_actual(x0, y0)
    delta_T_aprox = (Tx_valor * delta_x) + (Ty_valor * delta_y)
    T_nuevo_aprox = T_inicial + delta_T_aprox
    return T_nuevo_aprox, delta_T_aprox

def crear_superficie_temperatura():
    """Crea una superficie 3D de la función de temperatura."""
    x_range = np.linspace(0, 5, 50)
    y_range = np.linspace(0, 5, 50)
    X, Y = np.meshgrid(x_range, y_range)
    Z = 5 * X**2 + 5 * Y**2 - 20 * X - 20 * Y + 80
    return X, Y, Z

# =================================================================
# INICIALIZACIÓN DE SESIÓN
# =================================================================
if 'carga' not in st.session_state:
    st.session_state.carga = 2.0
if 'ventilador' not in st.session_state:
    st.session_state.ventilador = 2.0
if 'historia_temp' not in st.session_state:
    st.session_state.historia_temp = []
if 'tiempo' not in st.session_state:
    st.session_state.tiempo = 0

# =================================================================
# HEADER
# =================================================================
st.title("🌡️ TEM-SERVICE: Sistema de Control de Temperatura")
st.markdown("---")

# Descripción del sistema
with st.expander("📖 Acerca del Sistema", expanded=False):
    st.markdown("""
    ### Función de Temperatura
    $$T(x, y) = 5x^2 + 5y^2 - 20x - 20y + 80$$
    
    Donde:
    - **x**: Carga de Procesamiento (0-5)
    - **y**: Velocidad del Ventilador (0-5)
    - **T**: Temperatura resultante (°C)
    
    ### Derivadas Parciales
    - **∂T/∂x** = 10x - 20 (Sensibilidad a la Carga)
    - **∂T/∂y** = 10y - 20 (Sensibilidad al Ventilador)
    
    ### Objetivo
    Mantener la temperatura **por debajo de 60°C** ajustando la carga y el ventilador.
    """)

# =================================================================
# LAYOUT PRINCIPAL
# =================================================================

col1, col2 = st.columns([1, 1])

with col1:
    st.header("⚙️ Panel de Control")
    
    # Controles principales
    st.subheader("Controles Actuales")
    carga = st.slider(
        "🔧 Carga de Procesamiento (x)",
        min_value=0.0,
        max_value=5.0,
        value=st.session_state.carga,
        step=0.1,
        key="slider_carga"
    )
    
    ventilador = st.slider(
        "💨 Velocidad del Ventilador (y)",
        min_value=0.0,
        max_value=5.0,
        value=st.session_state.ventilador,
        step=0.1,
        key="slider_ventilador"
    )
    
    # Actualizar valores
    st.session_state.carga = carga
    st.session_state.ventilador = ventilador
    
    # Calcular temperatura actual
    T_actual = get_temperatura_actual(carga, ventilador)
    
    # Display de temperatura actual
    st.markdown("---")
    st.subheader("🌡️ Estado Actual del Sistema")
    
    # Determinar color según temperatura
    if T_actual < 50:
        color = "🟢"
        estado = "ÓPTIMO"
        bg_color = "#d4edda"
    elif T_actual < 60:
        color = "🟡"
        estado = "ADVERTENCIA"
        bg_color = "#fff3cd"
    else:
        color = "🔴"
        estado = "CRÍTICO"
        bg_color = "#f8d7da"
    
    st.markdown(f"""
    <div style='background-color: {bg_color}; padding: 20px; border-radius: 10px; text-align: center;'>
        <h1 style='margin: 0;'>{color} {T_actual:.2f}°C</h1>
        <h3 style='margin: 10px 0 0 0;'>Estado: {estado}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Sensibilidades
    st.markdown("---")
    st.subheader("📊 Sensibilidades (Derivadas Parciales)")
    
    Tx = get_sensibilidad_carga(carga)
    Ty = get_sensibilidad_ventilador(ventilador)
    
    col_sens1, col_sens2 = st.columns(2)
    
    with col_sens1:
        st.metric(
            label="∂T/∂x (Carga)",
            value=f"{Tx:.2f} °C",
            help="Cambio de temperatura por unidad de carga"
        )
    
    with col_sens2:
        st.metric(
            label="∂T/∂y (Ventilador)",
            value=f"{Ty:.2f} °C",
            help="Cambio de temperatura por unidad de ventilador"
        )
    
    st.info(f"""
    **Interpretación:**
    - Si aumentas la carga en 1 unidad → T cambia ~{Tx:.2f}°C
    - Si aumentas el ventilador en 1 unidad → T cambia ~{Ty:.2f}°C
    """)

with col2:
    st.header("🔮 Pronóstico de Cambios")
    
    st.markdown("""
    Usa el **Plano Tangente** para predecir cómo cambiará la temperatura 
    antes de hacer ajustes reales.
    """)
    
    st.subheader("Cambios Propuestos")
    
    delta_x = st.number_input(
        "Δx - Cambio en Carga",
        min_value=-2.0,
        max_value=2.0,
        value=0.0,
        step=0.1,
        help="Cambio propuesto en la carga"
    )
    
    delta_y = st.number_input(
        "Δy - Cambio en Ventilador",
        min_value=-2.0,
        max_value=2.0,
        value=0.0,
        step=0.1,
        help="Cambio propuesto en el ventilador"
    )
    
    # Calcular pronóstico
    T_predicha, delta_T = get_pronostico_temperatura(carga, ventilador, delta_x, delta_y)
    
    # Temperatura real si aplicamos el cambio
    T_real_nueva = get_temperatura_actual(carga + delta_x, ventilador + delta_y)
    error_aproximacion = abs(T_real_nueva - T_predicha)
    
    st.markdown("---")
    st.subheader("📈 Resultados del Pronóstico")
    
    col_pred1, col_pred2, col_pred3 = st.columns(3)
    
    with col_pred1:
        st.metric(
            label="T Actual",
            value=f"{T_actual:.2f}°C"
        )
    
    with col_pred2:
        st.metric(
            label="ΔT Estimado",
            value=f"{delta_T:+.2f}°C",
            delta=f"{delta_T:.2f}"
        )
    
    with col_pred3:
        # Determinar color de la predicción
        if T_predicha < 50:
            pred_color = "normal"
        elif T_predicha < 60:
            pred_color = "off"
        else:
            pred_color = "inverse"
        
        st.metric(
            label="T Predicha",
            value=f"{T_predicha:.2f}°C",
            delta=f"{T_predicha - T_actual:.2f}",
            delta_color=pred_color
        )
    
    # Comparación con valor real
    st.info(f"""
    **Aproximación del Plano Tangente:**
    - T predicha: {T_predicha:.2f}°C
    - T real (si aplicas el cambio): {T_real_nueva:.2f}°C
    - Error de aproximación: {error_aproximacion:.2f}°C
    """)
    
    # Botón para aplicar cambios
    if st.button("✅ Aplicar Cambios", type="primary", use_container_width=True):
        st.session_state.carga = max(0, min(5, carga + delta_x))
        st.session_state.ventilador = max(0, min(5, ventilador + delta_y))
        st.session_state.tiempo += 1
        st.session_state.historia_temp.append({
            'tiempo': st.session_state.tiempo,
            'temperatura': T_real_nueva,
            'carga': st.session_state.carga,
            'ventilador': st.session_state.ventilador
        })
        st.rerun()

# =================================================================
# VISUALIZACIÓN 3D
# =================================================================
st.markdown("---")
st.header("📊 Visualización de la Superficie de Temperatura")

tab1, tab2 = st.tabs(["🗺️ Mapa de Contorno", "🏔️ Superficie 3D"])

with tab1:
    # Crear mapa de contorno
    X, Y, Z = crear_superficie_temperatura()
    
    fig_contour = go.Figure(data=
        go.Contour(
            x=np.linspace(0, 5, 50),
            y=np.linspace(0, 5, 50),
            z=Z,
            colorscale='RdYlBu_r',
            contours=dict(
                showlabels=True,
                labelfont=dict(size=12, color='white')
            ),
            colorbar=dict(title="T (°C)")
        )
    )
    
    # Agregar punto actual
    fig_contour.add_trace(go.Scatter(
        x=[carga],
        y=[ventilador],
        mode='markers',
        marker=dict(size=15, color='red', symbol='x'),
        name='Posición Actual'
    ))
    
    # Agregar línea de temperatura crítica (T=60)
    fig_contour.add_shape(
        type="circle",
        xref="x", yref="y",
        x0=0, y0=0, x1=5, y1=5,
        line=dict(color="red", width=3, dash="dash"),
    )
    
    fig_contour.update_layout(
        title="Mapa de Contorno de Temperatura",
        xaxis_title="Carga (x)",
        yaxis_title="Ventilador (y)",
        height=500
    )
    
    st.plotly_chart(fig_contour, use_container_width=True)

with tab2:
    # Crear superficie 3D
    X, Y, Z = crear_superficie_temperatura()
    
    fig_3d = go.Figure(data=[
        go.Surface(
            x=np.linspace(0, 5, 50),
            y=np.linspace(0, 5, 50),
            z=Z,
            colorscale='RdYlBu_r',
            colorbar=dict(title="T (°C)")
        )
    ])
    
    # Agregar punto actual
    fig_3d.add_trace(go.Scatter3d(
        x=[carga],
        y=[ventilador],
        z=[T_actual],
        mode='markers',
        marker=dict(size=10, color='red'),
        name='Posición Actual'
    ))
    
    # Agregar plano en T=60
    x_plane = np.linspace(0, 5, 10)
    y_plane = np.linspace(0, 5, 10)
    X_plane, Y_plane = np.meshgrid(x_plane, y_plane)
    Z_plane = np.full_like(X_plane, 60)
    
    fig_3d.add_trace(go.Surface(
        x=x_plane,
        y=y_plane,
        z=Z_plane,
        opacity=0.5,
        colorscale=[[0, 'red'], [1, 'red']],
        showscale=False,
        name='Límite Crítico (60°C)'
    ))
    
    fig_3d.update_layout(
        title="Superficie 3D de Temperatura",
        scene=dict(
            xaxis_title="Carga (x)",
            yaxis_title="Ventilador (y)",
            zaxis_title="Temperatura (°C)",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.3)
            )
        ),
        height=600
    )
    
    st.plotly_chart(fig_3d, use_container_width=True)

# =================================================================
# HISTORIAL
# =================================================================
if st.session_state.historia_temp:
    st.markdown("---")
    st.header("📜 Historial de Operación")
    
    tiempos = [h['tiempo'] for h in st.session_state.historia_temp]
    temperaturas = [h['temperatura'] for h in st.session_state.historia_temp]
    
    fig_hist = go.Figure()
    
    fig_hist.add_trace(go.Scatter(
        x=tiempos,
        y=temperaturas,
        mode='lines+markers',
        name='Temperatura',
        line=dict(color='blue', width=3),
        marker=dict(size=8)
    ))
    
    # Línea de advertencia
    fig_hist.add_hline(y=60, line_dash="dash", line_color="red", 
                       annotation_text="Límite Crítico (60°C)")
    fig_hist.add_hline(y=50, line_dash="dash", line_color="orange", 
                       annotation_text="Advertencia (50°C)")
    
    fig_hist.update_layout(
        title="Evolución de la Temperatura",
        xaxis_title="Tiempo (ajustes)",
        yaxis_title="Temperatura (°C)",
        height=400
    )
    
    st.plotly_chart(fig_hist, use_container_width=True)
    
    if st.button("🔄 Reiniciar Historial"):
        st.session_state.historia_temp = []
        st.session_state.tiempo = 0
        st.rerun()

# =================================================================
# FOOTER CON ECUACIONES
# =================================================================
st.markdown("---")
st.markdown("""
### 📐 Fórmulas Utilizadas

**Función de Temperatura:**
$$T(x, y) = 5x^2 + 5y^2 - 20x - 20y + 80$$

**Aproximación del Plano Tangente:**
$$\\Delta T \\approx \\frac{\\partial T}{\\partial x}(x_0, y_0) \\cdot \\Delta x + \\frac{\\partial T}{\\partial y}(x_0, y_0) \\cdot \\Delta y$$

$$T_{\\text{nuevo}} \\approx T(x_0, y_0) + \\Delta T$$
""")