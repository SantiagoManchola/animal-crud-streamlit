"""
Delete Habitat View (Step 2 of progressive flow)
Expects st.session_state.selected_habitat_id to be set by the search view.
"""

import streamlit as st
from api.client import fetch_habitat_by_id, delete_habitat

session_key = "selected_habitat_id"


def render():
    st.title("🗑️ Eliminar Habitat")

    selected_id = st.session_state.get(session_key)
    if not selected_id:
        st.info("Primero busca un habitat en 'Buscar y Eliminar'.")
        if st.button("Ir a Buscar y Eliminar"):
            st.session_state["nav_target"] = None
            st.rerun()
        return

    with st.spinner("Cargando habitat..."):
        habitat = fetch_habitat_by_id(int(selected_id))

    if not habitat:
        st.error("No se pudo cargar el habitat. Vuelve a buscar.")
        if st.button("Volver a Buscar"):
            st.session_state.pop(session_key, None)
            st.session_state["nav_target"] = None
            st.rerun()
        return

    st.markdown("---")
    st.subheader("📋 Información del Habitat")

    covered_icon = "🏠" if habitat.get("isCovered", False) else "🌤️"
    covered_text = "Cubierto" if habitat.get("isCovered", False) else "Descubierto"

    st.markdown(f"""
    <div style=\"padding: 1.5rem; border: 2px solid #ff4b4b; border-radius: 8px; background-color: rgba(255, 75, 75, 0.1);\">
        <h3>🌳 {habitat.get('name', 'Sin nombre')}</h3>
        <p><strong>ID:</strong> {habitat.get('id', '')}</p>
        <p><strong>Área:</strong> {habitat.get('area', 0):.2f} m²</p>
        <p><strong>Fecha Establecimiento:</strong> {habitat.get('establishedDate', '').replace('T', ' ')}</p>
        <p><strong>Estado:</strong> {covered_icon} {covered_text}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.warning("⚠️ Esta acción no se puede deshacer.")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("✅ Confirmar Eliminación", type="primary", use_container_width=True):
            with st.spinner("Eliminando habitat..."):
                result = delete_habitat(habitat.get("id"))
            if result is True:
                st.success(f"✅ Habitat '{habitat.get('name', '')}' eliminado exitosamente!")
                st.balloons()
                st.session_state.pop(session_key, None)
                if st.button("Buscar otro habitat"):
                    st.session_state["nav_target"] = None
                    st.rerun()
            elif isinstance(result, dict) and result.get("error409"):
                st.error(result.get("message", "No se puede eliminar el habitat porque está asociado a animales."))
            else:
                st.error("❌ Error al eliminar el habitat. Intenta nuevamente.")
    with c2:
        if st.button("❌ Cancelar", use_container_width=True):
            st.session_state.pop(session_key, None)
            st.session_state["nav_target"] = None
            st.rerun()
