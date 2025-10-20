"""
Create Habitat View
Equivalente a components/views/habitat/create-habitat-view.tsx
"""

import streamlit as st
from datetime import datetime
from api.client import create_habitat, prepare_habitat_data


def render():
    """Render the create habitat view"""
    st.title("➕ Crear Habitat")
    st.markdown("Registra un nuevo habitat en el sistema")
    
    with st.form("create_habitat_form"):
        st.subheader("📝 Información del Habitat")
        
        # ID
        habitat_id = st.number_input(
            "ID (Identificador Numérico)",
            min_value=1,
            step=1,
            help="Identificador único del habitat"
        )
        
        # Name
        name = st.text_input(
            "Nombre del Habitat",
            placeholder="Ej: Sabana Africana, Bosque Tropical...",
            help="Nombre del habitat"
        )
        
        # Area
        area = st.number_input(
            "Área (m²)",
            min_value=1.0,
            step=1.0,
            format="%.2f",
            help="Área del habitat en metros cuadrados"
        )
        
        # Established Date Time
        col1, col2 = st.columns(2)
        with col1:
            established_date = st.date_input(
                "Fecha de Establecimiento",
                value=datetime.now().date(),
                help="Fecha de establecimiento del habitat"
            )
        with col2:
            established_time = st.time_input(
                "Hora de Establecimiento",
                value=datetime.now().time(),
                help="Hora de establecimiento del habitat"
            )
        
        # Is Covered
        is_covered = st.toggle(
            "¿Está cubierto?",
            value=False,
            help="Indica si el habitat tiene techo o cobertura"
        )
        
        # Submit button
        submit = st.form_submit_button("✅ Crear Habitat", use_container_width=True)
        
        if submit:
            # Validations
            if not name.strip():
                st.error("❌ El nombre del habitat es requerido")
                return
            
            if area <= 0:
                st.error("❌ El área debe ser mayor a 0")
                return
            
            # Prepare data
            established_datetime = f"{established_date}T{established_time}"
            
            data = {
                "id": int(habitat_id),
                "name": name.strip(),
                "area": float(area),
                "establishedDate": established_datetime,
                "isCovered": is_covered
            }
            
            # Prepare and send data
            prepared_data = prepare_habitat_data(data)
            
            with st.spinner("Creando habitat..."):
                result = create_habitat(prepared_data)
            
            if result is None:
                st.error("❌ Error al crear el habitat. Intenta nuevamente.")
            elif isinstance(result, dict) and result.get("error409"):
                st.error("❌ Ya existe un habitat con ese ID. Por favor usa otro ID.")
            else:
                st.success(f"✅ Habitat '{name}' creado exitosamente!")
                st.balloons()
                
                # Show created habitat details
                with st.expander("Ver detalles del habitat creado"):
                    st.json(result)
                
                # Flag success to show button outside form
                st.session_state["habitat_created_success"] = True
    
    # Button outside the form to avoid Streamlit API exception
    if st.session_state.get("habitat_created_success"):
        if st.button("Crear otro habitat"):
            st.session_state.pop("habitat_created_success", None)
            st.rerun()
