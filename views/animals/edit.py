"""
Edit Animal View (Step 2 of progressive flow)
Expects st.session_state.selected_animal_id to be set by the search view.
"""

import streamlit as st
from datetime import datetime
from api.client import fetch_animal_by_id, update_animal, fetch_habitats, prepare_animal_data


def render():
    st.title("✏️ Editar Animal")

    # Guard: selected id from step 1
    selected_id = st.session_state.get("selected_animal_id")
    if not selected_id:
        st.info("Primero busca un animal en 'Buscar y Editar'.")
        if st.button("Ir a Buscar y Editar"):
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

    habitats = fetch_habitats()

    post_success = False
    result_payload = None
    updated_name = None

    with st.form("edit_animal_form"):
        st.subheader("📝 Editar Información")

        st.number_input("ID (Solo lectura)", value=animal.get("id", 0), disabled=True)
        name = st.text_input("Nombre del Animal", value=animal.get("name", ""))
        weight = st.number_input("Peso (kg)", min_value=0.01, value=float(animal.get("weight", 0)), step=0.01, format="%.2f")

        # Birth DateTime parsing
        birth_datetime_str = animal.get("birthDateTime", "")
        if "T" in birth_datetime_str:
            date_part, time_part = birth_datetime_str.split("T")
            birth_date_value = datetime.strptime(date_part, "%Y-%m-%d").date()
            time_parts = time_part.split(":")
            birth_time_value = datetime.strptime(f"{time_parts[0]}:{time_parts[1]}", "%H:%M").time()
        else:
            birth_date_value = datetime.now().date()
            birth_time_value = datetime.now().time()

        c1, c2 = st.columns(2)
        with c1:
            birth_date = st.date_input("Fecha de Nacimiento", value=birth_date_value)
        with c2:
            birth_time = st.time_input("Hora de Nacimiento", value=birth_time_value)

        is_wild = st.toggle("¿Es un animal salvaje?", value=animal.get("isWild", False))

        # Habitat selector
        st.markdown("---")
        st.subheader("🌳 Habitat (Opcional)")
        options = ["Sin habitat asignado"]
        id_by_label = {"Sin habitat asignado": None}
        current_id = animal.get("habitat", {}).get("id") if animal.get("habitat") else None
        if habitats:
            for h in habitats:
                label = f"{h.get('name','')} (ID: {h.get('id')})"
                options.append(label)
                id_by_label[label] = h.get("id")

        if current_id is None:
            default_index = 0
        else:
            default_index = 0
            for i, label in enumerate(options):
                if id_by_label.get(label) == current_id:
                    default_index = i
                    break

        selected_label = st.selectbox("Seleccionar Habitat", options=options, index=default_index)

        c1, c2 = st.columns(2)
        with c1:
            submit = st.form_submit_button("✅ Actualizar Animal", use_container_width=True)
        with c2:
            cancel = st.form_submit_button("❌ Cancelar", use_container_width=True)

        if cancel:
            st.session_state.pop("selected_animal_id", None)
            st.session_state["nav_target"] = None
            st.rerun()

        if submit:
            if not name.strip():
                st.error("El nombre es requerido")
                return
            if weight <= 0:
                st.error("El peso debe ser mayor a 0")
                return

            birth_datetime = f"{birth_date}T{birth_time}"
            data = {
                "id": animal.get("id"),
                "name": name.strip(),
                "weight": float(weight),
                "birthDateTime": birth_datetime,
                "isWild": is_wild,
            }
            sel_id = id_by_label[selected_label]
            if sel_id:
                data["habitat"] = {"id": sel_id}

            prepared = prepare_animal_data(data)
            with st.spinner("Actualizando animal..."):
                result = update_animal(prepared)

            if result:
                st.success(f"✅ Animal '{name}' actualizado exitosamente!")
                st.balloons()
                with st.expander("Ver detalles actualizados"):
                    st.json(result)
                # Flag to show post-submit action outside the form
                post_success = True
                result_payload = result
                updated_name = name
            else:
                st.error("❌ Error al actualizar el animal. Intenta nuevamente.")

    # Post-submit action outside the form to comply with Streamlit form rules
    if post_success:
        if st.button("Volver a buscar otro"):
            st.session_state.pop("selected_animal_id", None)
            st.session_state["nav_target"] = None
            st.rerun()
