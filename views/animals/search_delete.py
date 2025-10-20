"""
Search Animal then proceed to Delete (progressive flow - Step 1)
Muestra solo búsqueda y detalles de solo lectura con botón para continuar a eliminación.
"""

import streamlit as st
from api.client import fetch_animal_by_id


def render():
    """Render the search step for deleting an animal"""
    st.title("🗑️ Buscar y Eliminar Animal")
    st.markdown("Busca un animal por ID. Verás la información y podrás continuar a la eliminación.")

    if "search_delete_result" not in st.session_state:
        st.session_state.search_delete_result = None

    st.subheader("🔍 Buscar Animal")
    c1, c2 = st.columns([3, 1])
    with c1:
        search_id = st.number_input(
            "ID del Animal",
            min_value=1,
            step=1,
            key="search_delete_animal_id",
            help="Ingresa el ID del animal que deseas consultar"
        )
    with c2:
        st.write("")
        st.write("")
        if st.button("🔍 Buscar", use_container_width=True):
            with st.spinner("Buscando animal..."):
                animal = fetch_animal_by_id(int(search_id))
            if animal:
                st.session_state.search_delete_result = animal
                st.success(f"✅ Animal encontrado: {animal.get('name', '')}")
            else:
                st.error("❌ No se encontró ningún animal con ese ID")
                st.session_state.search_delete_result = None

    if st.session_state.search_delete_result:
        animal = st.session_state.search_delete_result
        st.markdown("---")
        st.subheader("📋 Información del Animal (solo lectura)")
        st.markdown(f"""
        <div style="padding: 1.5rem; border: 1px solid #ddd; border-radius: 8px; background-color: #fafafa;">
            <h3>🐾 {animal.get('name', 'Sin nombre')}</h3>
            <p><strong>ID:</strong> {animal.get('id', '')}</p>
            <p><strong>Peso:</strong> {animal.get('weight', 0):.2f} kg</p>
            <p><strong>Fecha Nacimiento:</strong> {animal.get('birthDateTime', '').replace('T', ' ')}</p>
            <p><strong>Tipo:</strong> {'🦁 Salvaje' if animal.get('isWild', False) else '🏠 No salvaje'}</p>
            <p><strong>Habitat:</strong> {animal.get('habitat', {}).get('name', 'Sin habitat') if animal.get('habitat') else 'Sin habitat'}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("➡️ Continuar a Eliminación", type="primary", use_container_width=True):
                st.session_state["selected_animal_id"] = animal.get("id")
                st.session_state["nav_target"] = "animals_delete"
                st.rerun()
        with c2:
            if st.button("🔄 Nueva Búsqueda", use_container_width=True):
                st.session_state.search_delete_result = None
                st.session_state.pop("selected_animal_id", None)
                st.rerun()
