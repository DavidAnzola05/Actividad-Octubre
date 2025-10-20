import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

class DashboardBiblioteca_DAAC:
    def __init__(self, gestor_prestamos):
        self.gestor = gestor_prestamos

    def run_DAAC(self):
        st.set_page_config(
            page_title="Biblioteca SENA",
            page_icon="📚",
            layout="wide"
        )
        st.title("📚 Dashboard Biblioteca SENA Mosquera")
        df = self.gestor.df_prestamos.copy()
        if df.empty:
            st.warning("No hay datos para mostrar")
            return

        df['fecha'] = pd.to_datetime(df['fecha'])
        st.subheader("Estadísticas Generales")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Préstamos", len(df))
        col2.metric("Libros Devueltos", df['devuelto'].sum())
        col3.metric("Tasa de devolución (%)", round((df['devuelto'].sum() / len(df)) * 100, 2))
        col4.metric("Total Multas", df['multa'].sum())

        st.subheader("Préstamos por Tipo de Libro")
        tipo_counts = df['tipo_libro'].value_counts().reset_index()
        tipo_counts.columns = ['Tipo', 'Cantidad']
        fig_tipo = px.bar(tipo_counts, x='Tipo', y='Cantidad', color='Tipo', text='Cantidad')
        st.plotly_chart(fig_tipo, use_container_width=True)

        st.subheader("Libros más Prestados")
        top_n = st.slider("Seleccione la cantidad de libros", 1, 10, 5)
        top_libros = df['libro'].value_counts().head(top_n).reset_index()
        top_libros.columns = ['Libro', 'Veces Prestado']
        fig_libros = px.bar(top_libros, x='Libro', y='Veces Prestado', text='Veces Prestado')
        st.plotly_chart(fig_libros, use_container_width=True)

        st.subheader("Tabla de Préstamos Detallada")
        st.dataframe(df[['fecha', 'libro', 'usuario', 'tipo_libro', 'devuelto', 'multa']])

if __name__ == "__main__":
    class GestorDemo_DAAC:
        def __init__(self):
            self.df_prestamos = pd.DataFrame([
                {'fecha': datetime(2025,10,19), 'libro':'Python Avanzado','usuario':'Juan','tipo_libro':'Programación','devuelto':True,'multa':0},
                {'fecha': datetime(2025,10,20), 'libro':'Data Science','usuario':'Maria','tipo_libro':'Ciencia','devuelto':False,'multa':5},
                {'fecha': datetime(2025,10,21), 'libro':'Python Avanzado','usuario':'Carlos','tipo_libro':'Programación','devuelto':True,'multa':0},
                {'fecha': datetime(2025,10,22), 'libro':'Matemáticas','usuario':'Ana','tipo_libro':'Educativo','devuelto':False,'multa':2}
            ])

    gestor_daac = GestorDemo_DAAC()
    dashboard_daac = DashboardBiblioteca_DAAC(gestor_daac)
    dashboard_daac.run_DAAC()
