"""
Assign Keeper to Animal View
Vista para asignar cuidadores a animales y ver asignaciones
"""

import streamlit as st
from api.client import (
    fetch_all_animals_with_keepers,
    fetch_animal_by_id,
    fetch_keepers,
    assign_keeper_to_animal
)
import pandas as pd


def render():
    """Render the assign keeper to animal view"""
    
    st.title("🔗 Asignar Cuidador a Animal")
    st.markdown("Asigna o visualiza cuidadores asignados a animales")
    
    # Tabs for different operations
    tab1, tab2 = st.tabs(["📋 Ver Asignaciones", "➕ Asignar Cuidador"])
    
    # ==================== TAB 1: VIEW ASSIGNMENTS ====================
    with tab1:
        st.subheader("Ver todos los animales con sus cuidadores")
        
        if st.button("🔄 Cargar Asignaciones", use_container_width=True):
            with st.spinner("Cargando animales y cuidadores..."):
                animals_with_keepers = fetch_all_animals_with_keepers()
            
            if animals_with_keepers is None:
                st.error("❌ Error al cargar los datos. Verifica que el API esté activo.")
            elif len(animals_with_keepers) == 0:
                st.info("ℹ️ No hay animales registrados")
            else:
                st.success(f"✅ {len(animals_with_keepers)} animal(es) encontrado(s)")
                
                # Separate animals with and without keepers
                with_keeper = [a for a in animals_with_keepers if a.get('keeper')]
                without_keeper = [a for a in animals_with_keepers if not a.get('keeper')]
                
                # Display statistics
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Animales", len(animals_with_keepers))
                with col2:
                    st.metric("Con Cuidador", len(with_keeper))
                with col3:
                    st.metric("Sin Cuidador", len(without_keeper))
                
                st.markdown("---")
                
                # Display animals with keepers
                if with_keeper:
                    st.markdown("### 🟢 Animales con Cuidador Asignado")
                    display_data = []
                    for item in with_keeper:
                        animal = item.get('animal', {})
                        keeper = item.get('keeper', {})
                        display_data.append({
                            "ID Animal": animal.get("id", ""),
                            "Nombre Animal": animal.get("name", ""),
                            "Peso (kg)": f"{animal.get('weight', 0):.2f}",
                            "ID Cuidador": keeper.get("id", ""),
                            "Cuidador": f"{keeper.get('firstName', '')} {keeper.get('lastName', '')}",
                            "Email": keeper.get("email", ""),
                            "Especialización": keeper.get("specialization", ""),
                            "Experiencia": f"{keeper.get('yearsOfExperience', 0)} años"
                        })
                    
                    df = pd.DataFrame(display_data)
                    st.dataframe(df, use_container_width=True, hide_index=True)
                
                # Display animals without keepers
                if without_keeper:
                    st.markdown("### 🔴 Animales sin Cuidador Asignado")
                    display_data = []
                    for item in without_keeper:
                        animal = item.get('animal', {})
                        display_data.append({
                            "ID": animal.get("id", ""),
                            "Nombre": animal.get("name", ""),
                            "Peso (kg)": f"{animal.get('weight', 0):.2f}",
                            "Tipo": "🦁 Salvaje" if animal.get("isWild") else "🏠 No salvaje"
                        })
                    
                    df = pd.DataFrame(display_data)
                    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # ==================== TAB 2: ASSIGN KEEPER ====================
    with tab2:
        st.subheader("Asignar un cuidador a un animal")
        
        with st.form("assign_keeper_form"):
            # Animal ID input
            animal_id = st.number_input(
                "ID del Animal",
                min_value=1,
                step=1,
                help="Ingresa el ID del animal al que deseas asignar un cuidador"
            )
            
            # Load and display animal info
            if st.form_submit_button("🔍 Buscar Animal"):
                with st.spinner("Buscando animal..."):
                    animal = fetch_animal_by_id(int(animal_id))
                
                if animal:
                    st.session_state["assign_keeper_animal"] = animal
                    st.success(f"✅ Animal encontrado: {animal.get('name', '')}")
                else:
                    st.error("❌ No se encontró ningún animal con ese ID")
                    st.session_state["assign_keeper_animal"] = None
        
        # If animal is found, show keeper selection
        if st.session_state.get("assign_keeper_animal"):
            animal = st.session_state["assign_keeper_animal"]
            
            st.markdown("---")
            st.markdown("### 🐾 Animal Seleccionado")
            st.info(f"""
            **Nombre:** {animal.get('name', '')}  
            **ID:** {animal.get('id', '')}  
            **Peso:** {animal.get('weight', 0):.2f} kg  
            **Tipo:** {'🦁 Salvaje' if animal.get('isWild') else '🏠 No salvaje'}
            """)
            
            # Current keeper if any
            current_keeper_id = animal.get('keeperId')
            if current_keeper_id:
                st.warning(f"⚠️ Este animal ya tiene un cuidador asignado (ID: {current_keeper_id}). La asignación será reemplazada.")
            
            st.markdown("---")
            st.markdown("### 👤 Seleccionar Cuidador")
            
            # Load active keepers
            with st.spinner("Cargando cuidadores activos..."):
                keepers = fetch_keepers(is_active=True)
            
            if keepers and len(keepers) > 0:
                # Create keeper options
                keeper_options = {}
                for keeper in keepers:
                    label = f"{keeper.get('firstName', '')} {keeper.get('lastName', '')} - {keeper.get('specialization', '')} ({keeper.get('yearsOfExperience', 0)} años exp.)"
                    keeper_options[label] = keeper.get('id')
                
                selected_keeper_label = st.selectbox(
                    "Selecciona un cuidador activo",
                    options=list(keeper_options.keys()),
                    help="Solo se muestran cuidadores activos"
                )
                
                selected_keeper_id = keeper_options[selected_keeper_label]
                
                st.markdown("---")
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("✅ Asignar Cuidador", type="primary", use_container_width=True):
                        with st.spinner("Asignando cuidador..."):
                            result = assign_keeper_to_animal(animal.get('id'), selected_keeper_id)
                        
                        if result:
                            st.success(f"✅ Cuidador asignado exitosamente a '{animal.get('name', '')}'!")
                            st.balloons()
                            st.session_state.pop("assign_keeper_animal", None)
                            
                            with st.expander("Ver resultado"):
                                st.json(result)
                            
                            if st.button("Asignar otro"):
                                st.rerun()
                        else:
                            st.error("❌ Error al asignar el cuidador. Intenta nuevamente.")
                
                with col2:
                    if st.button("❌ Cancelar", use_container_width=True):
                        st.session_state.pop("assign_keeper_animal", None)
                        st.rerun()
            else:
                st.warning("⚠️ No hay cuidadores activos disponibles. Por favor, crea o activa cuidadores primero.")
    
    # Info section
    st.markdown("---")
    with st.expander("ℹ️ Información sobre la asignación de cuidadores"):
        st.markdown("""
        **Ver Asignaciones:**
        - Muestra todos los animales con su información de cuidador
        - Separados en dos grupos: con cuidador y sin cuidador
        - Incluye estadísticas generales
        
        **Asignar Cuidador:**
        - Busca un animal por su ID
        - Selecciona un cuidador activo de la lista
        - Si el animal ya tiene cuidador, será reemplazado
        - Solo se muestran cuidadores con estado activo
        
        **Nota:** La asignación valida automáticamente que el cuidador existe en el sistema.
        """)
