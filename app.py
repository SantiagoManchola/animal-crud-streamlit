"""
Animal CRUD - Streamlit Application
Main application file - Equivalente a app/page.tsx y layout.tsx en Next.js
"""

import streamlit as st

# Import views
from views import about
from views.animals import list_all as animals_list
from views.animals import create as animals_create
from views.animals import search_edit as animals_search_edit
from views.animals import search_delete as animals_search_delete
from views.animals import edit as animals_edit
from views.animals import delete as animals_delete
from views.animals import search as animals_search
from views.animals import assign_keeper as animals_assign_keeper
from views.habitats import list_all as habitats_list
from views.habitats import create as habitats_create
from views.habitats import search_edit as habitats_search_edit
from views.habitats import search_delete as habitats_search_delete
from views.habitats import edit as habitats_edit
from views.habitats import delete as habitats_delete
from views.habitats import master_detail as habitats_master_detail
from views.keepers import list_all as keepers_list
from views.keepers import create as keepers_create
from views.keepers import search_edit as keepers_search_edit
from views.keepers import search_delete as keepers_search_delete
from views.keepers import edit as keepers_edit
from views.keepers import delete as keepers_delete
from views.keepers import search as keepers_search


# Page configuration
st.set_page_config(
    page_title="Animal CRUD",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1e88e5;
        margin-bottom: 1rem;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
        padding: 0.5rem;
        background: linear-gradient(90deg, #1e88e5 0%, #42a5f5 100%);
        color: white;
        border-radius: 8px;
        text-align: center;
    }
    .nav-section {
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .nav-section-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #424242;
        margin-bottom: 0.5rem;
        padding: 0.3rem;
        border-left: 4px solid #1e88e5;
        padding-left: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown('<div class="sidebar-header">🐾 Animal CRUD</div>', unsafe_allow_html=True)
    st.markdown("### Navegación")
    
    # Main menu
    main_menu = st.radio(
        "Selecciona una sección:",
        ["Animales", "Habitats", "Cuidadores", "Acerca de"],
        label_visibility="collapsed",
        key="main_menu"
    )
    
    st.markdown("---")
    
    # Sub-menu based on main selection
    if main_menu == "Animales":
        st.markdown('<div class="nav-section-title">🐾 Gestión de Animales</div>', unsafe_allow_html=True)
        sub_menu = st.radio(
            "Operaciones:",
            [
                "Listar Todos",
                "Crear Animal",
                "Buscar y Editar",
                "Buscar y Eliminar",
                "🔍 Búsqueda Personalizada",
                "🔗 Asignar Cuidador"
            ],
            label_visibility="collapsed",
            key="animals_submenu"
        )
    elif main_menu == "Habitats":
        st.markdown('<div class="nav-section-title">🌳 Gestión de Habitats</div>', unsafe_allow_html=True)
        sub_menu = st.radio(
            "Operaciones:",
            [
                "Listar Todos",
                "Crear Habitat",
                "Buscar y Editar",
                "Buscar y Eliminar",
                "🌳 Habitats con Animales"
            ],
            label_visibility="collapsed",
            key="habitats_submenu"
        )
    elif main_menu == "Cuidadores":
        st.markdown('<div class="nav-section-title">👤 Gestión de Cuidadores</div>', unsafe_allow_html=True)
        sub_menu = st.radio(
            "Operaciones:",
            [
                "Listar Todos",
                "Crear Cuidador",
                "Buscar y Editar",
                "Buscar y Eliminar",
                "🔍 Búsqueda Personalizada"
            ],
            label_visibility="collapsed",
            key="keepers_submenu"
        )
    else:
        sub_menu = None
    
    # Footer in sidebar
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; font-size: 0.8rem; color: #666;">
        <p>Cliente Python con Streamlit</p>
        <p>Universidad 2025B</p>
    </div>
    """, unsafe_allow_html=True)

# Main content area - Render the selected view
st.markdown("---")

# Internal navigation target for progressive flows
nav_target = st.session_state.get("nav_target")

# Clear nav_target when switching main menu context
if nav_target:
    if (nav_target.startswith("animals_") and main_menu != "Animales") or (
        nav_target.startswith("habitats_") and main_menu != "Habitats"
    ) or (nav_target.startswith("keepers_") and main_menu != "Cuidadores"):
        st.session_state["nav_target"] = None
        nav_target = None

if main_menu == "Animales":
    # Progressive internal routing
    if nav_target == "animals_edit":
        if sub_menu == "Buscar y Editar":
            animals_edit.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if nav_target == "animals_delete":
        if sub_menu == "Buscar y Eliminar":
            animals_delete.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if sub_menu == "Listar Todos":
        animals_list.render()
    elif sub_menu == "Crear Animal":
        animals_create.render()
    elif sub_menu == "Buscar y Editar":
        animals_search_edit.render()
    elif sub_menu == "Buscar y Eliminar":
        animals_search_delete.render()
    elif sub_menu == "🔍 Búsqueda Personalizada":
        animals_search.render()
    elif sub_menu == "🔗 Asignar Cuidador":
        animals_assign_keeper.render()

elif main_menu == "Habitats":
    # Progressive internal routing
    if nav_target == "habitats_edit":
        if sub_menu == "Buscar y Editar":
            habitats_edit.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if nav_target == "habitats_delete":
        if sub_menu == "Buscar y Eliminar":
            habitats_delete.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if sub_menu == "Listar Todos":
        habitats_list.render()
    elif sub_menu == "Crear Habitat":
        habitats_create.render()
    elif sub_menu == "Buscar y Editar":
        habitats_search_edit.render()
    elif sub_menu == "Buscar y Eliminar":
        habitats_search_delete.render()
    elif sub_menu == "🌳 Habitats con Animales":
        habitats_master_detail.render()

elif main_menu == "Cuidadores":
    # Progressive internal routing
    if nav_target == "keepers_edit":
        if sub_menu == "Buscar y Editar":
            keepers_edit.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if nav_target == "keepers_delete":
        if sub_menu == "Buscar y Eliminar":
            keepers_delete.render()
            st.stop()
        else:
            st.session_state["nav_target"] = None
            nav_target = None
    if sub_menu == "Listar Todos":
        keepers_list.render()
    elif sub_menu == "Crear Cuidador":
        keepers_create.render()
    elif sub_menu == "Buscar y Editar":
        keepers_search_edit.render()
    elif sub_menu == "Buscar y Eliminar":
        keepers_search_delete.render()
    elif sub_menu == "🔍 Búsqueda Personalizada":
        keepers_search.render()

elif main_menu == "Acerca de":
    about.render()

# Hide Streamlit default elements
hide_streamlit_style = """
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
