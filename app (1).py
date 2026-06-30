import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de página de Streamlit
st.set_page_config(page_title="Dashboard Emergencias Hospital", layout="wide")

# Título Principal Actualizado
st.title('Hospital de Lima Norte - Dashboard de Control de Emergencias y Urgencias')
st.markdown("Analítica avanzada aplicada a la gestión operativa de pacientes críticos.")
st.markdown("---")

@st.cache_data
def cargar_datos():
    df = pd.read_csv('citas_medicas.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.month
    return df

df = cargar_datos()

col1, col2 = st.columns(2)

with col1:
    st.subheader('📊 Atenciones por Área de Especialidad Crítica')
    df_esp = df['especialidad'].value_counts().reset_index()
    df_esp.columns = ['Especialidad', 'Cantidad']
    
    fig1 = px.bar(
        df_esp, 
        x='Especialidad', 
        y='Cantidad', 
        color='Especialidad',
        text_auto=True,
        template="plotly_dark"  # Cambiado a tema oscuro para diferenciar el diseño
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader('🎯 Estado de Situación del Paciente')
    fig2 = px.pie(
        df, 
        names='estado', 
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

st.subheader('📈 Evolución Temporal Mensual de Casos de Urgencia')
citas_mes = df.groupby('mes').size().reset_index(name='Cantidad de Citas')
citas_mes.columns = ['Mes', 'Cantidad de Citas']

fig3 = px.line(
    citas_mes, 
    x='Mes', 
    y='Cantidad de Citas', 
    markers=True,
    labels={'Mes': 'Mes Evaluado (1-12)'},
    template="plotly_dark"
)
st.plotly_chart(fig3, use_container_width=True)
