"""
Edit Keeper View (Step 2 of progressive flow)
"""

import streamlit as st
from datetime import datetime
from api.client import fetch_keeper_by_id, update_keeper, prepare_keeper_data


def render():
    st.title("✏️ Editar Cuidador")

    # Guard: selected id from step 1
    selected_id = st.session_state.get("selected_keeper_id")
    if not selected_id:
        st.info("Primero busca un cuidador en 'Buscar y Editar'.")
        if st.button("Ir a Buscar y Editar"):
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

    post_success = False
    result_payload = None
    updated_name = None

    with st.form("edit_keeper_form"):
        st.subheader("📝 Editar Información")

        st.number_input("ID (Solo lectura)", value=keeper.get("id", 0), disabled=True)
        
        first_name = st.text_input("Nombre", value=keeper.get("firstName", ""))
        last_name = st.text_input("Apellido", value=keeper.get("lastName", ""))
        email = st.text_input("Email", value=keeper.get("email", ""))
        
        # Hire Date parsing
        hire_date_str = keeper.get("hireDate", "")
        if hire_date_str:
            try:
                hire_date_value = datetime.strptime(hire_date_str, "%Y-%m-%d").date()
            except:
                hire_date_value = datetime.now().date()
        else:
            hire_date_value = datetime.now().date()
        
        hire_date = st.date_input("Fecha de Contratación", value=hire_date_value)
        
        specialization = st.text_input("Especialización", value=keeper.get("specialization", ""))
        years_experience = st.number_input(
            "Años de Experiencia",
            min_value=0,
            value=int(keeper.get("yearsOfExperience", 0)),
            step=1
        )
        is_active = st.toggle("¿Está activo?", value=keeper.get("isActive", False))

        c1, c2 = st.columns(2)
        with c1:
            submit = st.form_submit_button("✅ Actualizar Cuidador", use_container_width=True)
        with c2:
            cancel = st.form_submit_button("❌ Cancelar", use_container_width=True)

        if cancel:
            st.session_state.pop("selected_keeper_id", None)
            st.session_state["nav_target"] = None
            st.rerun()

        if submit:
            if not first_name.strip():
                st.error("❌ El nombre es requerido")
                return
            if not last_name.strip():
                st.error("❌ El apellido es requerido")
                return
            if not email.strip():
                st.error("❌ El email es requerido")
                return
            if not specialization.strip():
                st.error("❌ La especialización es requerida")
                return
            if "@" not in email or "." not in email:
                st.error("❌ El formato del email no es válido")
                return

            data = {
                "id": keeper.get("id"),
                "firstName": first_name.strip(),
                "lastName": last_name.strip(),
                "email": email.strip(),
                "hireDate": str(hire_date),
                "specialization": specialization.strip(),
                "yearsOfExperience": int(years_experience),
                "isActive": is_active
            }

            prepared_data = prepare_keeper_data(data)

            with st.spinner("Actualizando cuidador..."):
                result = update_keeper(prepared_data)

            if result:
                post_success = True
                result_payload = result
                updated_name = f"{first_name} {last_name}"
            else:
                st.error("❌ No se pudo actualizar el cuidador. Intenta nuevamente.")

    # Success message and actions (outside form)
    if post_success:
        st.success(f"✅ Cuidador '{updated_name}' actualizado exitosamente!")
        st.balloons()
        with st.expander("Ver detalles actualizados"):
            st.json(result_payload)
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Editar otro cuidador", use_container_width=True):
                st.session_state.pop("selected_keeper_id", None)
                st.session_state["nav_target"] = None
                st.rerun()
        with c2:
            if st.button("Volver a lista", use_container_width=True):
                st.session_state.pop("selected_keeper_id", None)
                st.session_state["nav_target"] = None
                st.session_state["main_menu"] = "Keepers"
                st.session_state["keepers_submenu"] = "Listar Todos"
                st.rerun()
