"""
List All Animals View
Equivalente a components/views/list-all-view.tsx
"""

import streamlit as st
import pandas as pd
from api.client import fetch_animals


def render():
    """Render the list all animals view"""
    st.title("🐾 Listar Animales")
    st.markdown("Visualiza todos los animales registrados")
    
    # Filter section
    st.subheader("🔍 Filtros")
    filter_option = st.selectbox(
        "Tipo de animal",
        options=["all", "wild", "no_wild"],
        format_func=lambda x: {
            "all": "Todos los animales",
            "wild": "Solo salvajes",
            "no_wild": "Solo no salvajes"
        }[x],
        key="animal_filter"
    )
    
    # Fetch animals
    with st.spinner("Cargando animales..."):
        animals = fetch_animals(filter_option)
    
    if animals is None:
        st.error("❌ Error al cargar los animales. Verifica que el API esté corriendo.")
        return
    
    if len(animals) == 0:
        st.info("ℹ️ No se encontraron animales")
        return
    
    # Display count
    st.success(f"✅ {len(animals)} animal(es) encontrado(s)")
    
    # Convert to DataFrame for better display
    df_data = []
    for animal in animals:
        row = {
            "ID": animal.get("id", ""),
            "Nombre": animal.get("name", ""),
            "Peso (kg)": f"{animal.get('weight', 0):.2f}",
            "Fecha Nacimiento": animal.get("birthDateTime", "").replace("T", " "),
            "Tipo": "🦁 Salvaje" if animal.get("isWild", False) else "🏠 No salvaje",
            "Habitat": animal.get("habitat", {}).get("name", "Sin habitat") if animal.get("habitat") else "Sin habitat"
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
