"""
About View
Equivalente a components/views/about-view.tsx
"""

import streamlit as st
from api.client import check_health
import time


def render():
    """Render the about view"""
    # Header
    st.markdown("""
    <div style="margin-bottom: 2rem;">
        <h1 style="font-size: 2rem; font-weight: bold; margin-bottom: 0.5rem;">Acerca del Proyecto</h1>
        <p style="color: #666; font-size: 1.1rem;">
            Sistema de gestión CRUD para animales desarrollado con Streamlit y SpringBoot
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Información del Equipo
    st.markdown("---")
    with st.container():
        st.markdown("### 👥 Equipo de Desarrollo")
        st.caption("Información sobre los desarrolladores del proyecto")
        
        st.markdown("""
        <div style="margin: 1rem 0;">
            <p style="color: #666; font-size: 0.9rem;">Santiago Manchola</p>
            <p style="color: #666; font-size: 0.9rem;">Oscar Casallas</p>
            <p style="color: #666; font-size: 0.9rem;">Andres Nieto</p>
            <p style="color: #666; font-size: 0.9rem;">Jose Hidalgo</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("**Tecnologías Utilizadas**")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown("`Streamlit`")
        with col2:
            st.markdown("`Python`")
        with col3:
            st.markdown("`requests`")
        with col4:
            st.markdown("`SpringBoot`")
    
    # Modelo de Datos - Animal
    st.markdown("---")
    with st.container():
        st.markdown("### 🗄️ Modelo de Datos")
        st.caption("Estructura del objeto Animal")
        
        st.code("""Animal
  id: int
  name: string
  weight: double
  birthDateTime: LocalDateTime
  isWild: boolean
  Habitat: habitat""", language="python")
    
    # Modelo de Datos - Habitat
    with st.container():
        st.caption("Estructura del objeto Habitat")
        
        st.code("""Habitat
  id: int
  name: string
  area: double
  establishedDate: LocalDateTime
  isCovered: boolean""", language="python")
    
    # API Backend
    st.markdown("---")
    with st.container():
        st.markdown("### 🌐 API Backend")
        st.caption("Información sobre la API de SpringBoot")
        
        # Estado del API
        st.markdown("**Estado**")
        
        # Perform health check
        health_status = check_health()
        api_status = health_status.get("status")
        
        if api_status == "active":
            st.success("✅ API Activa", icon="✅")
        else:
            st.error("❌ API Inactiva", icon="❌")
        
        # Endpoints
        st.markdown("---")
        st.markdown("**Endpoints Disponibles**")
        
        # Animales
        st.markdown("**Animales**")
        st.markdown("""
        - `GET /api/animals` - Listar todos los animales
        - `GET /api/animals/:id` - Obtener animal por ID
        - `POST /api/animals` - Crear nuevo animal
        - `PUT /api/animals/:id` - Actualizar animal
        - `DELETE /api/animals/:id` - Eliminar animal
        - `GET /api/animals/search/by-weight?min_weight={valor}` ⭐ **NUEVO**
        - `GET /api/animals/search/by-name?name={texto}` ⭐ **NUEVO**
        """)
        
        # Habitat
        st.markdown("**Habitat**")
        st.markdown("""
        - `GET /api/habitat` - Listar todos los habitats
        - `GET /api/habitat/:id` - Obtener habitat por ID
        - `POST /api/habitat` - Crear nuevo habitat
        - `PUT /api/habitat/:id` - Actualizar habitat
        - `DELETE /api/habitat/:id` - Eliminar habitat
        - `GET /api/habitats/:id/with-animals` ⭐ **NUEVO** (Maestro-Detalle)
        - `GET /api/habitats/with-animals` ⭐ **NUEVO** (Todos con animales)
        """)
        
        # Health endpoint
        st.markdown("""
        - `GET /health` <span style="color: #999; font-size: 0.75rem;">(Estado del servidor)</span>
        """, unsafe_allow_html=True)
    
    # Auto-refresh toggle
    st.markdown("---")
    
    # New Features Section
    with st.container():
        st.markdown("### ⭐ Nuevas Funcionalidades (v1.1.0)")
        st.caption("Implementadas el 9 de Noviembre, 2025")
        
        st.markdown("**🔍 Búsqueda Personalizada de Animales**")
        st.markdown("""
        - **Por Peso Mínimo**: Encuentra animales con peso mayor o igual al especificado
        - **Por Nombre**: Búsqueda parcial en nombres (case-insensitive)
        """)
        
        st.markdown("**🌳 Vista Maestro-Detalle de Habitats**")
        st.markdown("""
        - Visualiza habitats con todos sus animales asociados
        - Vista de habitat individual o todos los habitats
        - Estadísticas completas por habitat
        """)
        
        st.info("💡 **Accede a estas funcionalidades desde el menú lateral:**\n- Animales → 🔍 Búsqueda Personalizada\n- Habitats → 🌳 Habitats con Animales")
    
    st.markdown("---")
    auto_refresh = st.toggle("🔄 Auto-refrescar estado del API cada 5 segundos", value=False)
    
    # Auto-refresh functionality
    if auto_refresh:
        time.sleep(5)
        st.rerun()
