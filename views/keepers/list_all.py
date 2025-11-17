"""
List All Keepers View
"""

import streamlit as st
import pandas as pd
from api.client import fetch_keepers


def render():
    """Render the list all keepers view"""
    st.title("👤 Listar Cuidadores")
    st.markdown("Visualiza todos los cuidadores registrados")
    
    # Filter section
    st.subheader("🔍 Filtros")
    filter_option = st.selectbox(
        "Estado del cuidador",
        options=["all", "active", "inactive"],
        format_func=lambda x: {
            "all": "Todos los cuidadores",
            "active": "Solo activos",
            "inactive": "Solo inactivos"
        }[x],
        key="keeper_filter"
    )
    
    # Convert filter to API parameter
    is_active = None
    if filter_option == "active":
        is_active = True
    elif filter_option == "inactive":
        is_active = False
    
    # Fetch keepers
    with st.spinner("Cargando cuidadores..."):
        keepers = fetch_keepers(is_active)
    
    if keepers is None:
        st.error("❌ Error al cargar los cuidadores. Verifica que el API esté corriendo.")
        return
    
    if len(keepers) == 0:
        st.info("ℹ️ No se encontraron cuidadores")
        return
    
    # Display count
    st.success(f"✅ {len(keepers)} cuidador(es) encontrado(s)")
    
    # Convert to DataFrame for better display
    df_data = []
    for keeper in keepers:
        row = {
            "ID": keeper.get("id", ""),
            "Nombre Completo": f"{keeper.get('firstName', '')} {keeper.get('lastName', '')}",
            "Email": keeper.get("email", ""),
            "Especialización": keeper.get("specialization", ""),
            "Experiencia (años)": keeper.get("yearsOfExperience", 0),
            "Fecha Contratación": keeper.get("hireDate", ""),
            "Estado": "✅ Activo" if keeper.get("isActive", False) else "❌ Inactivo"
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
