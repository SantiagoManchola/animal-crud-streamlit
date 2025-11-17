"""
Create Keeper View
"""

import streamlit as st
from datetime import datetime
from api.client import create_keeper, prepare_keeper_data


def render():
    """Render the create keeper view"""
    st.title("➕ Crear Cuidador")
    st.markdown("Registra un nuevo cuidador en el sistema")
    
    with st.form("create_keeper_form"):
        st.subheader("📝 Información del Cuidador")
        
        # ID (obligatorio)
        keeper_id = st.number_input(
            "ID (Identificador Numérico)",
            min_value=1,
            step=1,
            help="Identificador único del cuidador"
        )
        
        # First Name
        first_name = st.text_input(
            "Nombre",
            placeholder="Ej: Carlos",
            help="Nombre del cuidador"
        )
        
        # Last Name
        last_name = st.text_input(
            "Apellido",
            placeholder="Ej: Rodríguez",
            help="Apellido del cuidador"
        )
        
        # Email
        email = st.text_input(
            "Email",
            placeholder="ejemplo@zoo.com",
            help="Correo electrónico del cuidador"
        )
        
        # Hire Date
        hire_date = st.date_input(
            "Fecha de Contratación",
            value=datetime.now().date(),
            help="Fecha en que fue contratado el cuidador"
        )
        
        # Specialization
        specialization = st.text_input(
            "Especialización",
            placeholder="Ej: Mamíferos, Aves, Reptiles...",
            help="Área de especialización del cuidador"
        )
        
        # Years of Experience
        years_experience = st.number_input(
            "Años de Experiencia",
            min_value=0,
            step=1,
            help="Años de experiencia trabajando con animales"
        )
        
        # Is Active
        is_active = st.toggle(
            "¿Está activo?",
            value=True,
            help="Indica si el cuidador está actualmente activo"
        )
        
        # Submit button
        submit = st.form_submit_button("✅ Crear Cuidador", use_container_width=True)
        
        if submit:
            # Validations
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
            
            # Validate email format (basic)
            if "@" not in email or "." not in email:
                st.error("❌ El formato del email no es válido")
                return
            
            # Prepare data
            data = {
                "id": int(keeper_id),
                "firstName": first_name.strip(),
                "lastName": last_name.strip(),
                "email": email.strip(),
                "hireDate": str(hire_date),
                "specialization": specialization.strip(),
                "yearsOfExperience": int(years_experience),
                "isActive": is_active
            }
            
            # Prepare and send data
            prepared_data = prepare_keeper_data(data)
            
            with st.spinner("Creando cuidador..."):
                result = create_keeper(prepared_data)

            if result is None:
                st.error("❌ Error al crear el cuidador. Intenta nuevamente.")
            elif isinstance(result, dict) and result.get("error409"):
                st.error("❌ Ya existe un cuidador con ese ID o Email. Por favor usa otros valores.")
            elif isinstance(result, dict) and result.get("error"):
                status = result.get('status')
                body = result.get('body')
                
                # Handle 400 validation errors
                if status == 400 and isinstance(body, dict):
                    st.error(f"❌ Errores de validación:")
                    if body.get('validationErrors'):
                        for field, error_msg in body.get('validationErrors', {}).items():
                            st.error(f"  • **{field}**: {error_msg}")
                    with st.expander("Detalles completos del error"):
                        st.json(body)
                else:
                    st.error(f"❌ Error del servidor ({status}):")
                    with st.expander("Detalles del error"):
                        st.json(body)
            else:
                st.success(f"✅ Cuidador '{first_name} {last_name}' creado exitosamente!")
                st.balloons()

                # Show created keeper details
                with st.expander("Ver detalles del cuidador creado"):
                    st.json(result)
                
                # Flag success to show button outside form
                st.session_state["keeper_created_success"] = True
    
    # Button outside the form
    if st.session_state.get("keeper_created_success"):
        if st.button("Crear otro cuidador"):
            st.session_state.pop("keeper_created_success", None)
            st.rerun()
