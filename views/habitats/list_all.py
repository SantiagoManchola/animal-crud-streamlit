"""
List All Habitats View
Equivalente a components/views/habitat/list-all-habitats-view.tsx
"""

import streamlit as st
import pandas as pd
from api.client import fetch_habitats


def render():
    """Render the list all habitats view"""
    st.title("🌳 Listar Habitats")
    st.markdown("Visualiza todos los habitats registrados")
    
    # Filter section
    st.subheader("🔍 Filtros")
    filter_option = st.selectbox(
        "Cobertura",
        options=["all", "covered", "not_covered"],
        format_func=lambda x: {
            "all": "Todos los habitats",
            "covered": "Solo cubiertos",
            "not_covered": "Solo no cubiertos"
        }[x],
        key="habitat_filter"
    )
    
    # Fetch habitats
    with st.spinner("Cargando habitats..."):
        habitats = fetch_habitats(filter_option)
    
    if habitats is None:
        st.error("❌ Error al cargar los habitats. Verifica que el API esté corriendo.")
        return
    
    if len(habitats) == 0:
        st.info("ℹ️ No se encontraron habitats")
        return
    
    # Display count
    st.success(f"✅ {len(habitats)} habitat(s) encontrado(s)")
    
    # Convert to DataFrame for better display
    df_data = []
    for habitat in habitats:
        row = {
            "ID": habitat.get("id", ""),
            "Nombre": habitat.get("name", ""),
            "Área (m²)": f"{habitat.get('area', 0):.2f}",
            "Fecha Establecimiento": habitat.get("establishedDate", "").replace("T", " "),
            "Cubierto": "🏠 Sí" if habitat.get("isCovered", False) else "🌤️ No"
        }
        df_data.append(row)
    
    df = pd.DataFrame(df_data)
    
    # Display table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    
    # Refresh button
    if st.button("🔄 Refrescar", use_container_width=True):
        st.rerun()
