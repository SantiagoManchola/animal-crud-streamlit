"""
Habitat Master-Detail View
Vista maestro-detalle para habitats con sus animales
"""

import streamlit as st
from api.client import fetch_habitat_with_animals, fetch_all_habitats_with_animals, fetch_habitats
import pandas as pd
from datetime import datetime


def format_datetime_display(datetime_str: str) -> str:
    """Format datetime string for display"""
    try:
        dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return datetime_str


def render_habitat_card(habitat: dict):
    """Render a habitat card with its animals"""
    habitat_id = habitat.get("id", "N/A")
    habitat_name = habitat.get("name", "Sin nombre")
    area = habitat.get("area", 0.0)
    established = format_datetime_display(habitat.get("establishedDate", ""))
    is_covered = habitat.get("isCovered", False)
    animals = habitat.get("animals", [])
    
    # Habitat header
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 1.5rem; 
                border-radius: 12px; 
                margin-bottom: 1rem;
                color: white;">
        <h3 style="margin: 0; color: white;">🌳 {habitat_name}</h3>
        <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">ID: {habitat_id}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Habitat details
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Área", f"{area} m²")
    with col2:
        st.metric("Establecido", established.split()[0])
    with col3:
        st.metric("Cubierto", "✅ Sí" if is_covered else "❌ No")
    with col4:
        st.metric("🐾 Animales", len(animals))
    
    # Animals section
    st.markdown("---")
    if len(animals) == 0:
        st.info("ℹ️ Este habitat no tiene animales asociados")
    else:
        st.markdown(f"### 🐾 Animales en {habitat_name}")
        
        # Format animals data
        display_data = []
        for animal in animals:
            display_data.append({
                "ID": animal.get("id", "N/A"),
                "Nombre": animal.get("name", "N/A"),
                "Peso (kg)": animal.get("weight", 0.0),
                "Fecha de Nacimiento": format_datetime_display(animal.get("birthDateTime", "")),
                "¿Es Salvaje?": "✅ Sí" if animal.get("isWild") else "❌ No"
            })
        
        # Display as table
        df = pd.DataFrame(display_data)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
        
        # Animal statistics
        st.markdown("---")
        st.markdown("**Estadísticas de Animales:**")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total", len(animals))
        with col2:
            wild_count = sum([1 for a in animals if a.get("isWild")])
            st.metric("Salvajes", wild_count)
        with col3:
            total_weight = sum([a.get("weight", 0) for a in animals])
            st.metric("Peso Total", f"{total_weight:.2f} kg")
        with col4:
            avg_weight = total_weight / len(animals) if len(animals) > 0 else 0
            st.metric("Peso Promedio", f"{avg_weight:.2f} kg")


def render():
    """Render the habitat master-detail view"""
    
    # Header
    st.markdown("""
    <div style="margin-bottom: 2rem;">
        <h1 style="font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem;">🌳 Habitats y sus Animales</h1>
        <p style="color: #666; font-size: 1.1rem;">
            Vista Maestro-Detalle: Explora habitats con todos sus animales asociados
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # View mode tabs
    tab1, tab2 = st.tabs(["🔍 Ver Habitat Específico", "📋 Ver Todos los Habitats"])
    
    # ==================== TAB 1: SINGLE HABITAT ====================
    with tab1:
        st.markdown("### Buscar habitat por ID")
        st.caption("Visualiza un habitat específico con todos sus animales")
        
        # Get available habitats for selection
        with st.spinner("Cargando habitats..."):
            habitats_list = fetch_habitats()
        
        if habitats_list is None or len(habitats_list) == 0:
            st.warning("⚠️ No hay habitats disponibles o el API no está activo")
        else:
            # Create selection options
            habitat_options = {f"{h.get('name')} (ID: {h.get('id')})": h.get('id') for h in habitats_list}
            
            with st.form("search_habitat_form"):
                selected_habitat_name = st.selectbox(
                    "Selecciona un habitat",
                    options=list(habitat_options.keys()),
                    help="Elige el habitat que deseas ver con detalle"
                )
                
                submitted = st.form_submit_button("🔍 Ver Detalle", use_container_width=True, type="primary")
                
                if submitted:
                    habitat_id = habitat_options[selected_habitat_name]
                    
                    with st.spinner("Cargando habitat con animales..."):
                        habitat_data = fetch_habitat_with_animals(habitat_id)
                    
                    if habitat_data is None:
                        st.error("❌ Error al cargar el habitat. Verifica que el API esté activo.")
                    else:
                        st.success(f"✅ Habitat cargado exitosamente")
                        st.markdown("---")
                        render_habitat_card(habitat_data)
    
    # ==================== TAB 2: ALL HABITATS ====================
    with tab2:
        st.markdown("### Todos los habitats con sus animales")
        st.caption("Visualiza todos los habitats existentes con sus animales asociados")
        
        if st.button("🔄 Cargar Todos los Habitats", use_container_width=True, type="primary"):
            with st.spinner("Cargando todos los habitats con animales..."):
                all_habitats = fetch_all_habitats_with_animals()
            
            if all_habitats is None:
                st.error("❌ Error al cargar los habitats. Verifica que el API esté activo.")
            elif len(all_habitats) == 0:
                st.warning("⚠️ No hay habitats registrados en el sistema")
            else:
                st.success(f"✅ Se cargaron {len(all_habitats)} habitat(s)")
                
                # Global statistics
                st.markdown("---")
                st.markdown("### 📊 Estadísticas Globales")
                
                total_animals = sum([len(h.get("animals", [])) for h in all_habitats])
                total_area = sum([h.get("area", 0) for h in all_habitats])
                covered_count = sum([1 for h in all_habitats if h.get("isCovered")])
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Total Habitats", len(all_habitats))
                with col2:
                    st.metric("Total Animales", total_animals)
                with col3:
                    st.metric("Área Total", f"{total_area:.2f} m²")
                with col4:
                    st.metric("Habitats Cubiertos", covered_count)
                
                # Display each habitat
                st.markdown("---")
                st.markdown("### 🌳 Detalle de Cada Habitat")
                
                for idx, habitat in enumerate(all_habitats, 1):
                    with st.expander(f"**{idx}. {habitat.get('name')} - {len(habitat.get('animals', []))} animal(es)**", expanded=(idx == 1)):
                        render_habitat_card(habitat)
                        
                # Summary table
                st.markdown("---")
                st.markdown("### 📋 Resumen en Tabla")
                
                summary_data = []
                for habitat in all_habitats:
                    summary_data.append({
                        "ID": habitat.get("id", "N/A"),
                        "Nombre": habitat.get("name", "N/A"),
                        "Área (m²)": habitat.get("area", 0.0),
                        "Cubierto": "✅ Sí" if habitat.get("isCovered") else "❌ No",
                        "Cantidad de Animales": len(habitat.get("animals", []))
                    })
                
                df = pd.DataFrame(summary_data)
                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )
    
    # Info section
    st.markdown("---")
    with st.expander("ℹ️ Información sobre la vista Maestro-Detalle"):
        st.markdown("""
        **Vista Maestro-Detalle:**
        - **Maestro**: Información del Habitat (nombre, área, fecha de establecimiento, si está cubierto)
        - **Detalle**: Lista completa de animales que pertenecen a ese habitat
        
        **Opciones de Visualización:**
        1. **Ver Habitat Específico**: Selecciona un habitat para ver su detalle completo
        2. **Ver Todos los Habitats**: Carga todos los habitats con sus animales en una vista expandible
        
        **Características:**
        - Contador de animales por habitat
        - Estadísticas de peso (total y promedio)
        - Clasificación de animales (salvajes/domésticos)
        - Vista de tabla y tarjetas expandibles
        
        **Nota:** Esta funcionalidad utiliza los nuevos endpoints maestro-detalle del backend:
        - `GET /habitats/{id}/with-animals` - Para un habitat específico
        - `GET /habitats/with-animals` - Para todos los habitats
        """)
