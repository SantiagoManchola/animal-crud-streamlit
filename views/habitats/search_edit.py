"""
Search Habitat then proceed to Edit (progressive flow - Step 1)
Muestra solo búsqueda y detalles de solo lectura con botón para continuar a edición.
"""

import streamlit as st
from api.client import fetch_habitat_by_id


def render():
    """Render the search step for editing a habitat"""
    st.title("✏️ Buscar y Editar Habitat")
    st.markdown("Busca un habitat por ID. Verás la información y podrás continuar a la edición.")

    if "search_edit_habitat_result" not in st.session_state:
        st.session_state.search_edit_habitat_result = None

    st.subheader("🔍 Buscar Habitat")
    c1, c2 = st.columns([3, 1])
    with c1:
        search_id = st.number_input(
            "ID del Habitat",
            min_value=1,
            step=1,
            key="search_edit_habitat_id",
            help="Ingresa el ID del habitat que deseas consultar"
        )
    with c2:
        st.write("")
        st.write("")
        if st.button("🔍 Buscar", use_container_width=True):
            with st.spinner("Buscando habitat..."):
                habitat = fetch_habitat_by_id(int(search_id))
            if habitat:
                st.session_state.search_edit_habitat_result = habitat
                st.success(f"✅ Habitat encontrado: {habitat.get('name', '')}")
            else:
                st.error("❌ No se encontró ningún habitat con ese ID")
                st.session_state.search_edit_habitat_result = None

    if st.session_state.search_edit_habitat_result:
        habitat = st.session_state.search_edit_habitat_result
        st.markdown("---")
        st.subheader("� Información del Habitat (solo lectura)")
        covered_icon = "🏠" if habitat.get("isCovered", False) else "🌤️"
        covered_text = "Cubierto" if habitat.get("isCovered", False) else "Descubierto"
        st.markdown(f"""
        <div style="padding: 1.5rem; border: 1px solid #ddd; border-radius: 8px; background-color: #fafafa;">
            <h3>🌳 {habitat.get('name', 'Sin nombre')}</h3>
            <p><strong>ID:</strong> {habitat.get('id', '')}</p>
            <p><strong>Área:</strong> {habitat.get('area', 0):.2f} m²</p>
            <p><strong>Fecha Establecimiento:</strong> {habitat.get('establishedDate', '').replace('T', ' ')}</p>
            <p><strong>Estado:</strong> {covered_icon} {covered_text}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("➡️ Continuar a Edición", type="primary", use_container_width=True):
                st.session_state["selected_habitat_id"] = habitat.get("id")
                st.session_state["nav_target"] = "habitats_edit"
                st.rerun()
        with c2:
            if st.button("🔄 Nueva Búsqueda", use_container_width=True):
                st.session_state.search_edit_habitat_result = None
                st.session_state.pop("selected_habitat_id", None)
                st.rerun()
