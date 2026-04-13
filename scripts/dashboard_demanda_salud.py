# ==============================================
# dashboard_demanda_salud.py
# Dashboard interactivo con Streamlit
# Incluye: Demanda histórica, capacidad, predicciones 2025-2026
# ==============================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Configuración de la página
st.set_page_config(
    page_title="Dashboard Demanda Salud - Córdoba",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Modelo Predictivo de Demanda de Servicios de Salud")
st.subheader("Departamento de Córdoba, Colombia | 2017-2021 | Proyecciones 2025-2026")

# ==============================================
# 1. CARGAR DATOS
# ==============================================

@st.cache_data
def cargar_datos():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data', 'processed')
    
    # Demanda agregada
    demanda_path = os.path.join(data_dir, 'demanda_agregada.csv')
    demanda = pd.read_csv(demanda_path)
    
    # Capacidad REPS
    capacidad_path = os.path.join(data_dir, 'capacidad_reps_agregada.csv')
    capacidad = pd.read_csv(capacidad_path)
    
    # Predicciones
    predicciones_path = os.path.join(data_dir, 'predicciones_2025_2026.csv')
    try:
        predicciones = pd.read_csv(predicciones_path)
    except:
        predicciones = None
    
    return demanda, capacidad, predicciones

try:
    demanda, capacidad, predicciones = cargar_datos()
except Exception as e:
    st.error(f"❌ Error al cargar datos: {e}")
    st.stop()

st.sidebar.header("📊 Filtros")

# Obtener lista de municipios (excluyendo registros sin información)
municipios_validos = demanda[~demanda['municipio'].str.contains('SIN|INFORMACION', na=False)]['municipio'].unique()
municipios = sorted(municipios_validos)
municipio_seleccionado = st.sidebar.selectbox(
    "Seleccionar Municipio",
    options=municipios
)

# ==============================================
# 2. KPIs PRINCIPALES
# ==============================================

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_demanda = demanda['atenciones'].sum()
    st.metric("📈 Demanda Total", f"{total_demanda:,.0f}")

with col2:
    demanda_limpia = demanda[~demanda['municipio'].str.contains('SIN|INFORMACION', na=False)]
    total_municipios = demanda_limpia['municipio'].nunique()
    st.metric("🏙️ Municipios", total_municipios)

with col3:
    anos = sorted(demanda['año'].unique())
    st.metric("📅 Periodo", f"{anos[0]} - {anos[-1]}")

with col4:
    tipos = demanda['tipo_atencion'].nunique()
    st.metric("🏥 Tipos de servicio", tipos)

with col5:
    if predicciones is not None:
        # Calcular crecimiento promedio proyectado
        crecimiento_prom = predicciones['tasa_crecimiento'].mean()
        st.metric("📈 Crecimiento anual proyectado", f"{crecimiento_prom:.1f}%")
    else:
        st.metric("📈 Predicciones", "No disponibles")

# ==============================================
# 3. EVOLUCIÓN DE LA DEMANDA
# ==============================================

st.header("📈 Evolución de la Demanda")

# Datos agregados por año
demanda_anual = demanda.groupby('año')['atenciones'].sum().reset_index()

fig_evolucion = px.line(
    demanda_anual, 
    x='año', 
    y='atenciones',
    title='Demanda Total por Año (2017-2021)',
    markers=True,
    labels={'año': 'Año', 'atenciones': 'Atenciones'}
)
fig_evolucion.update_traces(line=dict(width=3, color='#2E86AB'), marker=dict(size=10))
st.plotly_chart(fig_evolucion, use_container_width=True)

# ==============================================
# 4. DEMANDA POR MUNICIPIO (Top 10)
# ==============================================

st.header("🏙️ Demanda por Municipio")

demanda_municipio = demanda.groupby('municipio')['atenciones'].sum().reset_index()
# Excluir registros sin información
demanda_municipio = demanda_municipio[~demanda_municipio['municipio'].str.contains('SIN|INFORMACION', na=False)]
demanda_municipio = demanda_municipio.sort_values('atenciones', ascending=False).head(10)

fig_barras = px.bar(
    demanda_municipio,
    x='municipio',
    y='atenciones',
    title='Top 10 Municipios por Demanda (2017-2021)',
    color='atenciones',
    color_continuous_scale='Reds',
    labels={'municipio': 'Municipio', 'atenciones': 'Atenciones'}
)
st.plotly_chart(fig_barras, use_container_width=True)

# ==============================================
# 5. DEMANDA POR TIPO DE SERVICIO
# ==============================================

st.header("🏥 Demanda por Tipo de Servicio")

# Mapear nombres para mejor visualización
mapeo_servicios = {
    'consultas': 'Consultas',
    'procedimientos de salud': 'Procedimientos',
    'hospitalizaciones': 'Hospitalizaciones',
    'urgencias': 'Urgencias'
}
demanda['tipo_atencion_nombre'] = demanda['tipo_atencion'].map(mapeo_servicios)

demanda_tipo = demanda.groupby(['año', 'tipo_atencion_nombre'])['atenciones'].sum().reset_index()

fig_tipo = px.line(
    demanda_tipo,
    x='año',
    y='atenciones',
    color='tipo_atencion_nombre',
    title='Evolución por Tipo de Servicio',
    markers=True,
    labels={'año': 'Año', 'atenciones': 'Atenciones', 'tipo_atencion_nombre': 'Tipo de Servicio'}
)
st.plotly_chart(fig_tipo, use_container_width=True)

# ==============================================
# 6. CAPACIDAD POR MUNICIPIO (Top 10)
# ==============================================

st.header("🏗️ Capacidad Instalada por Municipio (REPS 2026)")

capacidad_municipio = capacidad.groupby('municipio')['unidades'].sum().reset_index()
capacidad_municipio = capacidad_municipio.sort_values('unidades', ascending=False).head(10)

fig_capacidad = px.bar(
    capacidad_municipio,
    x='municipio',
    y='unidades',
    title='Top 10 Municipios por Capacidad (REPS 2026)',
    color='unidades',
    color_continuous_scale='Blues',
    labels={'municipio': 'Municipio', 'unidades': 'Unidades de Capacidad'}
)
st.plotly_chart(fig_capacidad, use_container_width=True)

# ==============================================
# 7. MAPA DE CALOR (Municipio vs Año)
# ==============================================

st.header("🗺️ Mapa de Calor: Demanda por Municipio y Año")

# Preparar datos para mapa de calor
demanda_pivot = demanda.pivot_table(
    index='municipio',
    columns='año',
    values='atenciones',
    aggfunc='sum'
).fillna(0)

# Excluir registros sin información
demanda_pivot = demanda_pivot[~demanda_pivot.index.str.contains('SIN|INFORMACION', na=False)]

# Seleccionar top municipios
top_municipios_heat = demanda.groupby('municipio')['atenciones'].sum().nlargest(15).index
top_municipios_heat = [m for m in top_municipios_heat if 'SIN' not in m and 'INFORMACION' not in m]
demanda_pivot_top = demanda_pivot.loc[top_municipios_heat]

fig_heatmap = px.imshow(
    demanda_pivot_top,
    text_auto='.0f',
    aspect='auto',
    title='Demanda por Municipio y Año (Top 15 municipios)',
    labels=dict(x='Año', y='Municipio', color='Atenciones'),
    color_continuous_scale='YlOrRd'
)
st.plotly_chart(fig_heatmap, use_container_width=True)

# ==============================================
# 8. PREDICCIONES 2025-2026 (NUEVO)
# ==============================================

if predicciones is not None:
    st.header("🔮 Predicciones de Demanda 2025-2026")
    
    # Filtrar predicciones para el municipio seleccionado
    pred_muni = predicciones[predicciones['municipio'] == municipio_seleccionado]
    
    if not pred_muni.empty:
        # Tabla de predicciones
        st.subheader(f"Predicciones para {municipio_seleccionado}")
        
        # Preparar datos para la tabla
        pred_table = pred_muni[['servicio', 'demanda_2021_real', 'prediccion_2025', 'prediccion_2026', 'tasa_crecimiento']].copy()
        pred_table.columns = ['Servicio', 'Demanda 2021 (real)', 'Predicción 2025', 'Predicción 2026', 'Tasa anual (%)']
        pred_table['Tasa anual (%)'] = pred_table['Tasa anual (%)'].apply(lambda x: f"{x:.1f}%")
        
        st.dataframe(pred_table, use_container_width=True)
        
        # Gráfico de predicciones
        fig_pred = go.Figure()
        
        # Datos históricos del municipio (últimos 3 años)
        datos_hist = demanda[(demanda['municipio'] == municipio_seleccionado) & 
                              (demanda['año'] >= 2019)].copy()
        
        for servicio in pred_muni['servicio'].unique():
            # Histórico
            hist_serv = datos_hist[datos_hist['tipo_atencion_nombre'] == servicio]
            if not hist_serv.empty:
                fig_pred.add_trace(go.Scatter(
                    x=hist_serv['año'],
                    y=hist_serv['atenciones'],
                    mode='lines+markers',
                    name=f'{servicio} (histórico)',
                    line=dict(dash='solid')
                ))
            
            # Predicciones
            pred_serv = pred_muni[pred_muni['servicio'] == servicio]
            if not pred_serv.empty:
                fig_pred.add_trace(go.Scatter(
                    x=[2025, 2026],
                    y=[pred_serv['prediccion_2025'].iloc[0], pred_serv['prediccion_2026'].iloc[0]],
                    mode='lines+markers',
                    name=f'{servicio} (proyección)',
                    line=dict(dash='dot')
                ))
        
        fig_pred.update_layout(
            title=f'Proyección de Demanda - {municipio_seleccionado}',
            xaxis_title='Año',
            yaxis_title='Atenciones',
            legend_title='Servicio'
        )
        st.plotly_chart(fig_pred, use_container_width=True)
        
        # Alertas basadas en predicciones
        st.subheader("📊 Alertas basadas en predicciones")
        crecimiento_alto = pred_muni[pred_muni['tasa_crecimiento'] > 10]
        if not crecimiento_alto.empty:
            st.warning(f"🚨 Servicios con crecimiento acelerado (>10% anual) en {municipio_seleccionado}:")
            for _, row in crecimiento_alto.iterrows():
                st.write(f"   - **{row['servicio']}**: {row['tasa_crecimiento']:.1f}% anual")
        else:
            st.success(f"✅ No hay servicios con crecimiento acelerado en {municipio_seleccionado}")
    else:
        st.info(f"No hay predicciones disponibles para {municipio_seleccionado}. Este municipio no fue incluido en el modelo predictivo por su menor volumen de demanda. Para planificación, consulte las tendencias departamentales.")
else:
    st.info("📭 No se encontraron predicciones. Ejecute el script de predicciones primero.")

# ==============================================
# 9. DETALLE POR MUNICIPIO SELECCIONADO
# ==============================================

st.header(f"📊 Detalle histórico: {municipio_seleccionado}")

demanda_muni = demanda[demanda['municipio'] == municipio_seleccionado]

if not demanda_muni.empty:
    fig_muni = px.bar(
        demanda_muni,
        x='año',
        y='atenciones',
        color='tipo_atencion_nombre',
        title=f'Evolución de la Demanda en {municipio_seleccionado}',
        labels={'año': 'Año', 'atenciones': 'Atenciones', 'tipo_atencion_nombre': 'Tipo de Servicio'},
        barmode='group'
    )
    st.plotly_chart(fig_muni, use_container_width=True)

    # Tabla de datos históricos
    st.subheader("Datos históricos")
    hist_table = demanda_muni[['año', 'tipo_atencion_nombre', 'atenciones']].copy()
    hist_table = hist_table.sort_values(['año', 'tipo_atencion_nombre'])
    hist_table.columns = ['Año', 'Servicio', 'Atenciones']
    st.dataframe(hist_table, use_container_width=True)
else:
    st.warning(f"No hay datos disponibles para {municipio_seleccionado}")

# ==============================================
# 10. ALERTAS TEMPRANAS (históricas)
# ==============================================

st.header("⚠️ Alertas Tempranas (Crecimiento histórico 2017→2021)")

# Calcular crecimiento por municipio
crecimiento = demanda.groupby(['municipio', 'año'])['atenciones'].sum().reset_index()
crecimiento_2017 = crecimiento[crecimiento['año'] == 2017].set_index('municipio')['atenciones']
crecimiento_2021 = crecimiento[crecimiento['año'] == 2021].set_index('municipio')['atenciones']

# Alinear índices
municipios_comunes = crecimiento_2017.index.intersection(crecimiento_2021.index)
crecimiento_2017 = crecimiento_2017[municipios_comunes]
crecimiento_2021 = crecimiento_2021[municipios_comunes]

crecimiento_pct = ((crecimiento_2021 - crecimiento_2017) / crecimiento_2017 * 100).dropna()
crecimiento_pct = crecimiento_pct.sort_values(ascending=False)

alertas = crecimiento_pct[crecimiento_pct > 100]

if len(alertas) > 0:
    st.warning(f"🚨 {len(alertas)} municipios con crecimiento histórico >100% requieren atención prioritaria:")
    
    # Convertir a DataFrame para mejor visualización
    alertas_df = pd.DataFrame({
        'Municipio': alertas.index,
        'Crecimiento (%)': alertas.values
    }).head(10)
    st.dataframe(alertas_df, use_container_width=True)
else:
    st.success("✅ No hay municipios con crecimiento acelerado en el periodo histórico")

# ==============================================
# 11. NOTA METODOLÓGICA
# ==============================================

st.sidebar.markdown("---")
st.sidebar.info("""
**📋 Nota metodológica:**
- **Fuente de datos:** RIPS 2017-2021 y REPS 2026
- **Ministerio de Salud y Protección Social**
- **Metodología:** CRISP-DM
- **Modelo predictivo:** Promedio móvil ponderado con intervalos de confianza del 20%
- **Predicciones:** 2025-2026 basadas en tendencia histórica 2017-2021
""")

st.sidebar.markdown("---")
st.sidebar.caption("Dashboard desarrollado para la Especialización en Analítica de Datos | 2026")