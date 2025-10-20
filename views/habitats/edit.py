"""
Edit Habitat View (Step 2 of progressive flow)
Expects st.session_state.selected_habitat_id to be set by the search view.
"""

import streamlit as st
from datetime import datetime
from api.client import fetch_habitat_by_id, update_habitat, prepare_habitat_data


session_key = "selected_habitat_id"

def render():
    st.title("✏️ Editar Habitat")

    selected_id = st.session_state.get(session_key)
    if not selected_id:
        st.info("Primero busca un habitat en 'Buscar y Editar'.")
        if st.button("Ir a Buscar y Editar"):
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

    post_success = False
    result_payload = None
    updated_name = None

    with st.form("edit_habitat_form"):
        st.subheader("📝 Editar Información")

        st.number_input("ID (Solo lectura)", value=habitat.get("id", 0), disabled=True)
        name = st.text_input("Nombre del Habitat", value=habitat.get("name", ""))
        area = st.number_input("Área (m²)", min_value=0.01, value=float(habitat.get("area", 0)), step=0.01, format="%.2f")

        established_datetime_str = habitat.get("establishedDate", "")
        if "T" in established_datetime_str:
            date_part, time_part = established_datetime_str.split("T")
            established_date_value = datetime.strptime(date_part, "%Y-%m-%d").date()
            time_parts = time_part.split(":")
            established_time_value = datetime.strptime(f"{time_parts[0]}:{time_parts[1]}", "%H:%M").time()
        else:
            established_date_value = datetime.now().date()
            established_time_value = datetime.now().time()

        c1, c2 = st.columns(2)
        with c1:
            established_date = st.date_input("Fecha de Establecimiento", value=established_date_value)
        with c2:
            established_time = st.time_input("Hora de Establecimiento", value=established_time_value)

        is_covered = st.toggle("¿Está cubierto?", value=habitat.get("isCovered", False))

        c1, c2 = st.columns(2)
        with c1:
            submit = st.form_submit_button("✅ Actualizar Habitat", use_container_width=True)
        with c2:
            cancel = st.form_submit_button("❌ Cancelar", use_container_width=True)

        if cancel:
            st.session_state.pop(session_key, None)
            st.session_state["nav_target"] = None
            st.rerun()

        if submit:
            if not name.strip():
                st.error("El nombre es requerido")
                return
            if area <= 0:
                st.error("El área debe ser mayor a 0")
                return

            established_datetime = f"{established_date}T{established_time}"
            data = {
                "id": habitat.get("id"),
                "name": name.strip(),
                "area": float(area),
                "establishedDate": established_datetime,
                "isCovered": is_covered,
            }
            prepared = prepare_habitat_data(data)
            with st.spinner("Actualizando habitat..."):
                result = update_habitat(prepared)
            if result:
                st.success(f"✅ Habitat '{name}' actualizado exitosamente!")
                st.balloons()
                with st.expander("Ver detalles actualizados"):
                    st.json(result)
                # Flag to show post-submit action outside the form
                post_success = True
                result_payload = result
                updated_name = name
            else:
                st.error("❌ Error al actualizar el habitat. Intenta nuevamente.")

    # Post-submit action outside the form to comply with Streamlit form rules
    if post_success:
        if st.button("Volver a buscar otro"):
            st.session_state.pop(session_key, None)
            st.session_state["nav_target"] = None
            st.rerun()
