"""
Search Keeper then proceed to Edit (progressive flow - Step 1)
"""

import streamlit as st
from api.client import fetch_keeper_by_id


def render():
    """Render the search step for editing a keeper"""
    st.title("✏️ Buscar y Editar Cuidador")
    st.markdown("Busca un cuidador por ID. Verás la información y podrás continuar a la edición.")

    if "search_edit_keeper_result" not in st.session_state:
        st.session_state.search_edit_keeper_result = None

    st.subheader("🔍 Buscar Cuidador")
    c1, c2 = st.columns([3, 1])
    with c1:
        search_id = st.number_input(
            "ID del Cuidador",
            min_value=1,
            step=1,
            key="search_edit_keeper_id",
            help="Ingresa el ID del cuidador que deseas consultar"
        )
    with c2:
        st.write("")
        st.write("")
        if st.button("🔍 Buscar", use_container_width=True):
            with st.spinner("Buscando cuidador..."):
                keeper = fetch_keeper_by_id(int(search_id))
            if keeper:
                st.session_state.search_edit_keeper_result = keeper
                st.success(f"✅ Cuidador encontrado: {keeper.get('firstName', '')} {keeper.get('lastName', '')}")
            else:
                st.error("❌ No se encontró ningún cuidador con ese ID")
                st.session_state.search_edit_keeper_result = None

    if st.session_state.search_edit_keeper_result:
        keeper = st.session_state.search_edit_keeper_result
        st.markdown("---")
        st.subheader("👤 Información del Cuidador (solo lectura)")
        st.markdown(f"""
        <div style="padding: 1.5rem; border: 1px solid #ddd; border-radius: 8px; background-color: #fafafa;">
            <h3>👤 {keeper.get('firstName', '')} {keeper.get('lastName', '')}</h3>
            <p><strong>ID:</strong> {keeper.get('id', '')}</p>
            <p><strong>Email:</strong> {keeper.get('email', '')}</p>
            <p><strong>Especialización:</strong> {keeper.get('specialization', '')}</p>
            <p><strong>Experiencia:</strong> {keeper.get('yearsOfExperience', 0)} años</p>
            <p><strong>Fecha Contratación:</strong> {keeper.get('hireDate', '')}</p>
            <p><strong>Estado:</strong> {'✅ Activo' if keeper.get('isActive', False) else '❌ Inactivo'}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("➡️ Continuar a Edición", type="primary", use_container_width=True):
                st.session_state["selected_keeper_id"] = keeper.get("id")
                st.session_state["nav_target"] = "keepers_edit"
                st.rerun()
        with c2:
            if st.button("🔄 Nueva Búsqueda", use_container_width=True):
                st.session_state.search_edit_keeper_result = None
                st.session_state.pop("selected_keeper_id", None)
                st.rerun()
