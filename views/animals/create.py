"""
Create Animal View
Equivalente a components/views/create-view.tsx
"""

import streamlit as st
from datetime import datetime
from api.client import create_animal, fetch_habitats, prepare_animal_data


def render():
    """Render the create animal view"""
    st.title("➕ Crear Animal")
    st.markdown("Registra un nuevo animal en el sistema")
    
    # Load habitats for selection
    habitats = fetch_habitats()
    
    with st.form("create_animal_form"):
        st.subheader("📝 Información del Animal")
        
        # ID (obligatorio)
        animal_id = st.number_input(
            "ID (Identificador Numérico)",
            min_value=1,
            step=1,
            help="Identificador único del animal"
        )
        
        # Name
        name = st.text_input(
            "Nombre del Animal",
            placeholder="Ej: León, Tigre, Perro...",
            help="Nombre del animal"
        )
        
        # Weight
        weight = st.number_input(
            "Peso (kg)",
            min_value=1.0,
            step=1.0,
            format="%.2f",
            help="Peso del animal en kilogramos"
        )
        
        # Birth DateTime
        col1, col2 = st.columns(2)
        with col1:
            birth_date = st.date_input(
                "Fecha de Nacimiento",
                value=datetime.now().date(),
                help="Fecha de nacimiento del animal"
            )
        with col2:
            birth_time = st.time_input(
                "Hora de Nacimiento",
                value=datetime.now().time(),
                help="Hora de nacimiento del animal"
            )
        
        # Is Wild
        is_wild = st.toggle(
            "¿Es un animal salvaje?",
            value=False,
            help="Indica si el animal es salvaje o no"
        )
        
        # Habitat (optional)
        st.markdown("---")
        st.subheader("🌳 Habitat (Opcional)")
        
        habitat_options = ["Sin habitat asignado"]
        habitat_map = {0: None}
        
        if habitats:
            for habitat in habitats:
                habitat_name = f"{habitat.get('name', '')} (ID: {habitat.get('id', '')})"
                habitat_options.append(habitat_name)
                habitat_map[habitat.get('id')] = habitat
        
        selected_habitat_display = st.selectbox(
            "Seleccionar Habitat",
            options=habitat_options,
            help="Asignar un habitat al animal (opcional)"
        )
        
        # Submit button
        submit = st.form_submit_button("✅ Crear Animal", use_container_width=True)
        
        if submit:
            # Validations
            if not name.strip():
                st.error("❌ El nombre del animal es requerido")
                return
            
            if weight <= 0:
                st.error("❌ El peso debe ser mayor a 0")
                return
            
            # Prepare data
            birth_datetime = f"{birth_date}T{birth_time}"
            
            data = {
                "id": int(animal_id),
                "name": name.strip(),
                "weight": float(weight),
                "birthDateTime": birth_datetime,
                "isWild": is_wild
            }
            
            # Add habitat if selected
            if selected_habitat_display != "Sin habitat asignado":
                # Extract ID from selection
                for hab_id, habitat in habitat_map.items():
                    if habitat and habitat.get('name') in selected_habitat_display:
                        data["habitat"] = {"id": hab_id}
                        break
            
            # Prepare and send data
            prepared_data = prepare_animal_data(data)
            
            with st.spinner("Creando animal..."):
                result = create_animal(prepared_data)

            if result is None:
                st.error("❌ Error al crear el animal. Intenta nuevamente.")
            elif isinstance(result, dict) and result.get("error409"):
                st.error("❌ Ya existe un animal con ese ID. Por favor usa otro ID.")
            elif isinstance(result, dict) and result.get("error"):
                status = result.get('status')
                body = result.get('body')
                
                # Handle 400 validation errors with field-specific messages
                if status == 400 and isinstance(body, dict) and body.get('fieldErrors'):
                    st.error(f"❌ Errores de validación ({body.get('message', 'Validation failed')}):")
                    field_errors = body.get('fieldErrors', {})
                    for field, error_msg in field_errors.items():
                        st.error(f"  • **{field}**: {error_msg}")
                    with st.expander("Detalles completos del error"):
                        st.json(body)
                else:
                    st.error(f"❌ Error del servidor ({status}):")
                    with st.expander("Detalles del error"):
                        st.json(body)
            else:
                st.success(f"✅ Animal '{name}' creado exitosamente!")
                st.balloons()

                # Show created animal details
                with st.expander("Ver detalles del animal creado"):
                    st.json(result)
                
                # Flag success to show button outside form
                st.session_state["animal_created_success"] = True
    
    # Button outside the form to avoid Streamlit API exception
    if st.session_state.get("animal_created_success"):
        if st.button("Crear otro animal"):
            st.session_state.pop("animal_created_success", None)
            st.rerun()
