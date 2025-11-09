"""
Animal Search View
Vista para búsqueda personalizada de animales
"""

import streamlit as st
from api.client import search_animals_by_weight, search_animals_by_name
import pandas as pd
from datetime import datetime


def format_datetime_display(datetime_str: str) -> str:
    """Format datetime string for display"""
    try:
        dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return datetime_str


def render():
    """Render the animal search view"""
    
    # Header
    st.markdown("""
    <div style="margin-bottom: 2rem;">
        <h1 style="font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem;">🔍 Búsqueda de Animales</h1>
        <p style="color: #666; font-size: 1.1rem;">
            Encuentra animales por peso mínimo o por nombre
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Search type tabs
    tab1, tab2 = st.tabs(["🏋️ Buscar por Peso", "📝 Buscar por Nombre"])
    
    # ==================== TAB 1: SEARCH BY WEIGHT ====================
    with tab1:
        st.markdown("### Buscar animales por peso mínimo")
        st.caption("Encuentra todos los animales con un peso mayor o igual al especificado (ordenados de mayor a menor peso)")
        
        with st.form("search_by_weight_form"):
            min_weight = st.number_input(
                "Peso mínimo (kg)",
                min_value=0.0,
                max_value=10000.0,
                value=50.0,
                step=10.0,
                help="Ingresa el peso mínimo en kilogramos"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                if min_weight < 0:
                    st.error("❌ El peso mínimo debe ser un valor positivo")
                else:
                    with st.spinner("Buscando animales..."):
                        results = search_animals_by_weight(min_weight)
                    
                    if results is None:
                        st.error("❌ Error al buscar animales. Verifica que el API esté activo.")
                    elif len(results) == 0:
                        st.warning(f"⚠️ No se encontraron animales con peso mayor o igual a {min_weight} kg")
                    else:
                        st.success(f"✅ Se encontraron {len(results)} animal(es)")
                        
                        # Format data for display
                        display_data = []
                        for animal in results:
                            display_data.append({
                                "ID": animal.get("id", "N/A"),
                                "Nombre": animal.get("name", "N/A"),
                                "Peso (kg)": animal.get("weight", 0.0),
                                "Fecha de Nacimiento": format_datetime_display(animal.get("birthDateTime", "")),
                                "¿Es Salvaje?": "✅ Sí" if animal.get("isWild") else "❌ No",
                                "Habitat": animal.get("habitat", {}).get("name", "Sin habitat") if animal.get("habitat") else "Sin habitat"
                            })
                        
                        # Display as table
                        df = pd.DataFrame(display_data)
                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )
                        
                        # Statistics
                        st.markdown("---")
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Total Encontrados", len(results))
                        with col2:
                            max_weight = max([a.get("weight", 0) for a in results])
                            st.metric("Peso Máximo", f"{max_weight} kg")
                        with col3:
                            min_weight_found = min([a.get("weight", 0) for a in results])
                            st.metric("Peso Mínimo", f"{min_weight_found} kg")
                        with col4:
                            avg_weight = sum([a.get("weight", 0) for a in results]) / len(results)
                            st.metric("Peso Promedio", f"{avg_weight:.2f} kg")
    
    # ==================== TAB 2: SEARCH BY NAME ====================
    with tab2:
        st.markdown("### Buscar animales por nombre")
        st.caption("Encuentra animales cuyo nombre contenga el texto especificado (búsqueda parcial, no sensible a mayúsculas)")
        
        with st.form("search_by_name_form"):
            search_name = st.text_input(
                "Nombre a buscar",
                placeholder="Ej: león, elefante, jirafa...",
                help="Ingresa el texto que deseas buscar en el nombre del animal"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                if not search_name or search_name.strip() == "":
                    st.error("❌ Por favor ingresa un texto para buscar")
                else:
                    with st.spinner("Buscando animales..."):
                        results = search_animals_by_name(search_name.strip())
                    
                    if results is None:
                        st.error("❌ Error al buscar animales. Verifica que el API esté activo.")
                    elif len(results) == 0:
                        st.warning(f"⚠️ No se encontraron animales con el nombre '{search_name}'")
                    else:
                        st.success(f"✅ Se encontraron {len(results)} animal(es) con '{search_name}'")
                        
                        # Format data for display
                        display_data = []
                        for animal in results:
                            display_data.append({
                                "ID": animal.get("id", "N/A"),
                                "Nombre": animal.get("name", "N/A"),
                                "Peso (kg)": animal.get("weight", 0.0),
                                "Fecha de Nacimiento": format_datetime_display(animal.get("birthDateTime", "")),
                                "¿Es Salvaje?": "✅ Sí" if animal.get("isWild") else "❌ No",
                                "Habitat": animal.get("habitat", {}).get("name", "Sin habitat") if animal.get("habitat") else "Sin habitat"
                            })
                        
                        # Display as table
                        df = pd.DataFrame(display_data)
                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )
                        
                        # Statistics
                        st.markdown("---")
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Encontrados", len(results))
                        with col2:
                            wild_count = sum([1 for a in results if a.get("isWild")])
                            st.metric("Animales Salvajes", wild_count)
                        with col3:
                            domestic_count = len(results) - wild_count
                            st.metric("Animales Domésticos", domestic_count)
    
    # Info section
    st.markdown("---")
    with st.expander("ℹ️ Información sobre las búsquedas"):
        st.markdown("""
        **Búsqueda por Peso Mínimo:**
        - Retorna todos los animales con peso mayor o igual al especificado
        - Los resultados están ordenados de mayor a menor peso
        - El peso debe ser un valor positivo en kilogramos
        
        **Búsqueda por Nombre:**
        - Búsqueda parcial: encuentra animales que contengan el texto ingresado
        - No es sensible a mayúsculas/minúsculas
        - Por ejemplo, buscar "león" encontrará "León", "león", "LEÓN", etc.
        
        **Nota:** Ambas búsquedas utilizan los nuevos endpoints personalizados del backend.
        """)
