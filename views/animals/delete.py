"""
Delete Animal View (Step 2 of progressive flow)
Expects st.session_state.selected_animal_id to be set by the search view.
"""

import streamlit as st
from api.client import fetch_animal_by_id, delete_animal


def render():
    st.title("🗑️ Eliminar Animal")

    selected_id = st.session_state.get("selected_animal_id")
    if not selected_id:
        st.info("Primero busca un animal en 'Buscar y Eliminar'.")
        if st.button("Ir a Buscar y Eliminar"):
            st.session_state["nav_target"] = None
            st.rerun()
        return

    with st.spinner("Cargando animal..."):
        animal = fetch_animal_by_id(int(selected_id))

    if not animal:
        st.error("No se pudo cargar el animal. Vuelve a buscar.")
        if st.button("Volver a Buscar"):
            st.session_state.pop("selected_animal_id", None)
            st.session_state["nav_target"] = None
            st.rerun()
        return

    st.markdown("---")
    st.subheader("📋 Información del Animal")
    st.markdown(f"""
    <div style="padding: 1.5rem; border: 2px solid #ff4b4b; border-radius: 8px; background-color: rgba(255, 75, 75, 0.1);">
        <h3>🐾 {animal.get('name', 'Sin nombre')}</h3>
        <p><strong>ID:</strong> {animal.get('id', '')}</p>
        <p><strong>Peso:</strong> {animal.get('weight', 0):.2f} kg</p>
        <p><strong>Fecha Nacimiento:</strong> {animal.get('birthDateTime', '').replace('T', ' ')}</p>
        <p><strong>Tipo:</strong> {'🦁 Salvaje' if animal.get('isWild', False) else '🏠 No salvaje'}</p>
        <p><strong>Habitat:</strong> {animal.get('habitat', {}).get('name', 'Sin habitat') if animal.get('habitat') else 'Sin habitat'}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.warning("⚠️ Esta acción no se puede deshacer.")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("✅ Confirmar Eliminación", type="primary", use_container_width=True):
            with st.spinner("Eliminando animal..."):
                result = delete_animal(animal.get("id"))
            if result:
                st.success(f"✅ Animal '{animal.get('name', '')}' eliminado exitosamente!")
                st.balloons()
                st.session_state.pop("selected_animal_id", None)
                if st.button("Buscar otro animal"):
                    st.session_state["nav_target"] = None
                    st.rerun()
            else:
                st.error("❌ Error al eliminar el animal. Intenta nuevamente.")
    with c2:
        if st.button("❌ Cancelar", use_container_width=True):
            st.session_state.pop("selected_animal_id", None)
            st.session_state["nav_target"] = None
            st.rerun()
