"""
Delete Keeper View (Step 2 of progressive flow)
"""

import streamlit as st
from api.client import fetch_keeper_by_id, delete_keeper


def render():
    st.title("🗑️ Eliminar Cuidador")

    selected_id = st.session_state.get("selected_keeper_id")
    if not selected_id:
        st.info("Primero busca un cuidador en 'Buscar y Eliminar'.")
        if st.button("Ir a Buscar y Eliminar"):
            st.session_state["nav_target"] = None
            st.rerun()
        return

    with st.spinner("Cargando cuidador..."):
        keeper = fetch_keeper_by_id(int(selected_id))

    if not keeper:
        st.error("No se pudo cargar el cuidador. Vuelve a buscar.")
        if st.button("Volver a Buscar"):
            st.session_state.pop("selected_keeper_id", None)
            st.session_state["nav_target"] = None
            st.rerun()
        return

    st.warning("⚠️ Confirmación de Eliminación")
    st.markdown(f"""
    <div style="padding: 1.5rem; border: 2px solid #f44336; border-radius: 8px; background-color: #ffebee;">
        <h3 style="color: #c62828;">¿Estás seguro de eliminar este cuidador?</h3>
        <p><strong>ID:</strong> {keeper.get('id', '')}</p>
        <p><strong>Nombre:</strong> {keeper.get('firstName', '')} {keeper.get('lastName', '')}</p>
        <p><strong>Email:</strong> {keeper.get('email', '')}</p>
        <p><strong>Especialización:</strong> {keeper.get('specialization', '')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("❌ Cancelar", use_container_width=True):
            st.session_state.pop("selected_keeper_id", None)
            st.session_state["nav_target"] = None
            st.rerun()
    
    with c2:
        if st.button("🗑️ Confirmar Eliminación", type="primary", use_container_width=True):
            with st.spinner("Eliminando cuidador..."):
                success = delete_keeper(int(selected_id))
            
            if success:
                st.success(f"✅ Cuidador '{keeper.get('firstName', '')} {keeper.get('lastName', '')}' eliminado exitosamente!")
                st.balloons()
                st.session_state.pop("selected_keeper_id", None)
                st.session_state["nav_target"] = None
                
                if st.button("Volver a lista"):
                    st.rerun()
            else:
                st.error("❌ No se pudo eliminar el cuidador. Intenta nuevamente.")
