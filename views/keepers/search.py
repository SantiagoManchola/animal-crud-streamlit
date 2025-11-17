"""
Keeper Search View
Vista para búsqueda personalizada de cuidadores
"""

import streamlit as st
from api.client import (
    search_keepers_by_name, 
    search_keepers_by_specialization, 
    search_keepers_by_experience,
    search_active_keepers_by_specialization
)
import pandas as pd


def render():
    """Render the keeper search view"""
    
    # Header
    st.markdown("""
    <div style="margin-bottom: 2rem;">
        <h1 style="font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem;">🔍 Búsqueda de Cuidadores</h1>
        <p style="color: #666; font-size: 1.1rem;">
            Encuentra cuidadores por nombre, especialización o experiencia
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Search type tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📝 Por Nombre", 
        "🎓 Por Especialización", 
        "⭐ Por Experiencia",
        "✅ Activos por Especialización"
    ])
    
    # ==================== TAB 1: SEARCH BY NAME ====================
    with tab1:
        st.markdown("### Buscar cuidadores por nombre")
        st.caption("Encuentra cuidadores cuyo nombre o apellido contenga el texto especificado")
        
        with st.form("search_by_name_form"):
            search_name = st.text_input(
                "Nombre a buscar",
                placeholder="Ej: Carlos, María, Rodríguez...",
                help="Ingresa el texto que deseas buscar en el nombre o apellido"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                if not search_name or search_name.strip() == "":
                    st.error("❌ Por favor ingresa un texto para buscar")
                else:
                    with st.spinner("Buscando cuidadores..."):
                        results = search_keepers_by_name(search_name.strip())
                    
                    if results is None:
                        st.error("❌ Error al buscar cuidadores. Verifica que el API esté activo.")
                    elif len(results) == 0:
                        st.warning(f"⚠️ No se encontraron cuidadores con '{search_name}'")
                    else:
                        st.success(f"✅ Se encontraron {len(results)} cuidador(es)")
                        display_results(results)
    
    # ==================== TAB 2: SEARCH BY SPECIALIZATION ====================
    with tab2:
        st.markdown("### Buscar cuidadores por especialización")
        st.caption("Encuentra todos los cuidadores con una especialización específica")
        
        with st.form("search_by_specialization_form"):
            specialization = st.text_input(
                "Especialización",
                placeholder="Ej: Mamíferos, Aves, Reptiles...",
                help="Ingresa la especialización exacta"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                if not specialization or specialization.strip() == "":
                    st.error("❌ Por favor ingresa una especialización")
                else:
                    with st.spinner("Buscando cuidadores..."):
                        results = search_keepers_by_specialization(specialization.strip())
                    
                    if results is None:
                        st.error("❌ Error al buscar cuidadores. Verifica que el API esté activo.")
                    elif len(results) == 0:
                        st.warning(f"⚠️ No se encontraron cuidadores con especialización '{specialization}'")
                    else:
                        st.success(f"✅ Se encontraron {len(results)} cuidador(es)")
                        display_results(results)
    
    # ==================== TAB 3: SEARCH BY EXPERIENCE ====================
    with tab3:
        st.markdown("### Buscar cuidadores por experiencia mínima")
        st.caption("Encuentra cuidadores con al menos X años de experiencia (ordenados por experiencia)")
        
        with st.form("search_by_experience_form"):
            min_years = st.number_input(
                "Años mínimos de experiencia",
                min_value=0,
                max_value=50,
                value=5,
                step=1,
                help="Ingresa los años mínimos de experiencia"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                with st.spinner("Buscando cuidadores..."):
                    results = search_keepers_by_experience(int(min_years))
                
                if results is None:
                    st.error("❌ Error al buscar cuidadores. Verifica que el API esté activo.")
                elif len(results) == 0:
                    st.warning(f"⚠️ No se encontraron cuidadores con al menos {min_years} años de experiencia")
                else:
                    st.success(f"✅ Se encontraron {len(results)} cuidador(es)")
                    display_results(results)
    
    # ==================== TAB 4: ACTIVE BY SPECIALIZATION ====================
    with tab4:
        st.markdown("### Buscar cuidadores activos por especialización")
        st.caption("Encuentra solo cuidadores activos con una especialización específica")
        
        with st.form("search_active_by_spec_form"):
            specialization = st.text_input(
                "Especialización",
                placeholder="Ej: Mamíferos, Aves, Reptiles...",
                help="Ingresa la especialización exacta"
            )
            
            submitted = st.form_submit_button("🔍 Buscar", use_container_width=True, type="primary")
            
            if submitted:
                if not specialization or specialization.strip() == "":
                    st.error("❌ Por favor ingresa una especialización")
                else:
                    with st.spinner("Buscando cuidadores activos..."):
                        results = search_active_keepers_by_specialization(specialization.strip())
                    
                    if results is None:
                        st.error("❌ Error al buscar cuidadores. Verifica que el API esté activo.")
                    elif len(results) == 0:
                        st.warning(f"⚠️ No se encontraron cuidadores activos con especialización '{specialization}'")
                    else:
                        st.success(f"✅ Se encontraron {len(results)} cuidador(es) activo(s)")
                        display_results(results)
    
    # Info section
    st.markdown("---")
    with st.expander("ℹ️ Información sobre las búsquedas"):
        st.markdown("""
        **Búsqueda por Nombre:**
        - Búsqueda parcial en nombre y apellido
        - No es sensible a mayúsculas/minúsculas
        
        **Búsqueda por Especialización:**
        - Búsqueda exacta de la especialización
        - Retorna todos los cuidadores (activos e inactivos)
        
        **Búsqueda por Experiencia:**
        - Retorna cuidadores con >= años especificados
        - Ordenados de mayor a menor experiencia
        
        **Activos por Especialización:**
        - Similar a búsqueda por especialización
        - Filtra solo cuidadores con estado activo
        """)


def display_results(keepers):
    """Display keeper results in a formatted table"""
    display_data = []
    for keeper in keepers:
        display_data.append({
            "ID": keeper.get("id", "N/A"),
            "Nombre Completo": f"{keeper.get('firstName', '')} {keeper.get('lastName', '')}",
            "Email": keeper.get("email", ""),
            "Especialización": keeper.get("specialization", ""),
            "Experiencia (años)": keeper.get("yearsOfExperience", 0),
            "Fecha Contratación": keeper.get("hireDate", ""),
            "Estado": "✅ Activo" if keeper.get("isActive") else "❌ Inactivo"
        })
    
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
        st.metric("Total Encontrados", len(keepers))
    with col2:
        active_count = sum([1 for k in keepers if k.get("isActive")])
        st.metric("Activos", active_count)
    with col3:
        max_exp = max([k.get("yearsOfExperience", 0) for k in keepers])
        st.metric("Máx. Experiencia", f"{max_exp} años")
    with col4:
        avg_exp = sum([k.get("yearsOfExperience", 0) for k in keepers]) / len(keepers)
        st.metric("Exp. Promedio", f"{avg_exp:.1f} años")
