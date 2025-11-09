# 🐾 Animal CRUD - Cliente Python (Streamlit)

Cliente Python con **Streamlit** que replica **TODAS** las funcionalidades del cliente Next.js para gestión de Animales y Habitats.

## 📋 Características

### Gestión de Animales

- ✅ **Listar Todos**: Ver todos los animales con filtros (todos/salvajes/no salvajes)
- ✅ **Crear**: Registrar nuevos animales con validaciones
- ✅ **Buscar y Editar**: Buscar por ID y modificar información
- ✅ **Buscar y Eliminar**: Buscar por ID y eliminar con confirmación
- ✅ **🔍 Búsqueda Personalizada** ⭐ **NUEVO**:
  - Buscar animales por peso mínimo
  - Buscar animales por nombre (búsqueda parcial)

### Gestión de Habitats

- ✅ **Listar Todos**: Ver todos los habitats con filtros (todos/cubiertos/no cubiertos)
- ✅ **Crear**: Registrar nuevos habitats con validaciones
- ✅ **Buscar y Editar**: Buscar por ID y modificar información
- ✅ **Buscar y Eliminar**: Buscar por ID y eliminar con confirmación
- ✅ **🌳 Habitats con Animales** ⭐ **NUEVO**:
  - Vista Maestro-Detalle de habitats con sus animales
  - Ver habitat específico o todos los habitats con animales
  - Estadísticas completas por habitat

### Características Adicionales

- ✅ **Acerca de**: Ver información del sistema y estado del API (health check cada 5 segundos)

### Características Técnicas

- ✅ Manejo de errores 409 (conflictos de IDs duplicados y asociaciones)
- ✅ Validación de formularios
- ✅ Formato de fecha con segundos automático
- ✅ Filtrado server-side
- ✅ Health check en tiempo real
- ✅ Mensajes de éxito/error
- ✅ Asignación opcional de habitat a animales

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Spring Boot API corriendo en `http://localhost:8080`

### Paso 1: Clonar o descargar el proyecto

```bash
cd /ruta/al/proyecto/animal-crud-streamlit
```

### Paso 2: Crear entorno virtual (Recomendado)

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### Paso 3: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Verificar que el API esté corriendo

Asegúrate de que tu Spring Boot API esté corriendo en:

```
http://localhost:8080
```

Endpoints requeridos:

- `GET/POST http://localhost:8080/animals`
- `GET/PUT/DELETE http://localhost:8080/animals/{id}`
- `GET http://localhost:8080/animals?is_wild=all|wild|no_wild`
- `GET http://localhost:8080/animals/search/by-weight?min_weight={valor}` ⭐ **NUEVO**
- `GET http://localhost:8080/animals/search/by-name?name={texto}` ⭐ **NUEVO**
- `GET/POST http://localhost:8080/habitats`
- `GET/PUT/DELETE http://localhost:8080/habitats/{id}`
- `GET http://localhost:8080/habitats?is_covered=true|false`
- `GET http://localhost:8080/habitats/{id}/with-animals` ⭐ **NUEVO**
- `GET http://localhost:8080/habitats/with-animals` ⭐ **NUEVO**
- `GET http://localhost:8080/health`

### Paso 5: Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en:

```
http://localhost:8501
```

## 📁 Estructura del Proyecto

```
animal-crud-streamlit/
├── app.py                          # Aplicación principal
├── api/
│   └── client.py                   # Cliente API (equivalente a utils.ts)
├── views/
│   ├── animals/
│   │   ├── list_all.py            # Listar todos los animales
│   │   ├── create.py              # Crear animal
│   │   ├── search_edit.py         # Buscar y editar animal
│   │   ├── search_delete.py       # Buscar y eliminar animal
│   │   └── search.py              # 🔍 Búsqueda personalizada ⭐ NUEVO
│   ├── habitats/
│   │   ├── list_all.py            # Listar todos los habitats
│   │   ├── create.py              # Crear habitat
│   │   ├── search_edit.py         # Buscar y editar habitat
│   │   ├── search_delete.py       # Buscar y eliminar habitat
│   │   └── master_detail.py       # 🌳 Vista Maestro-Detalle ⭐ NUEVO
│   └── about.py                   # Información y health check
├── requirements.txt                # Dependencias
└── README.md                       # Este archivo
```

## 🎨 Uso de la Aplicación

### Navegación

Utiliza el **sidebar** (panel lateral izquierdo) para navegar entre las diferentes secciones:

- **Animales**: Gestión completa de animales
- **Habitats**: Gestión completa de habitats
- **Acerca de**: Información del sistema

### Operaciones CRUD

#### Crear Animal/Habitat

1. Selecciona "Crear" en el menú correspondiente
2. Completa todos los campos requeridos
3. Para animales: opcionalmente selecciona un habitat
4. Haz clic en "Crear"

#### Listar Todos

1. Selecciona "Listar Todos"
2. Usa los filtros para ver categorías específicas
3. Los datos se actualizan automáticamente

#### Buscar y Editar

1. Selecciona "Buscar y Editar"
2. Ingresa el ID a buscar
3. Modifica los campos que desees
4. Haz clic en "Actualizar"

#### Buscar y Eliminar

1. Selecciona "Buscar y Eliminar"
2. Ingresa el ID a buscar
3. Revisa la información
4. Confirma la eliminación

#### 🔍 Búsqueda Personalizada de Animales ⭐ NUEVO

1. Selecciona "🔍 Búsqueda Personalizada"
2. Elige entre dos tipos de búsqueda:
   - **Por Peso Mínimo**: Ingresa el peso mínimo en kg
   - **Por Nombre**: Ingresa el texto a buscar (parcial, case-insensitive)
3. Haz clic en "Buscar"
4. Visualiza los resultados con estadísticas

#### 🌳 Habitats con Animales ⭐ NUEVO

1. Selecciona "🌳 Habitats con Animales"
2. Elige entre dos vistas:
   - **Ver Habitat Específico**: Selecciona un habitat para ver su detalle completo
   - **Ver Todos los Habitats**: Carga todos los habitats con sus animales
3. Explora la vista Maestro-Detalle con estadísticas completas

### Manejo de Errores

La aplicación maneja los siguientes errores:

- **409 - ID Duplicado**: Al crear un animal/habitat con ID existente
- **409 - Asociación**: Al intentar eliminar un habitat asociado a animales
- **404 - No Encontrado**: Al buscar un ID que no existe
- **500 - Error del Servidor**: Problemas de conexión con el API

## 🔧 Configuración del API

Si tu API está en una URL diferente, modifica la constante `API_URL` en `api/client.py`:

```python
API_URL = "http://localhost:8080"  # Cambia esto si es necesario
```

## 📊 Características Adicionales

### Health Check Automático

En la página "Acerca de", el sistema verifica el estado del API cada 5 segundos:

- 🟢 **API Activa**: Conectado correctamente
- 🔴 **API Inactiva**: No se puede conectar
- 🟡 **Verificando**: Comprobando conexión

### Validaciones

- IDs numéricos requeridos
- Nombres no pueden estar vacíos
- Pesos y áreas deben ser mayores a 0
- Fechas requeridas con formato correcto
- Habitat opcional en animales

### Filtros Server-Side

- **Animales**: `?is_wild=all|wild|no_wild`
- **Habitats**: `?is_covered=true|false`

## 🐛 Solución de Problemas

### Error: "Connection refused"

- Verifica que el Spring Boot API esté corriendo en `http://localhost:8080`
- Verifica que no haya un firewall bloqueando la conexión

### Error: "ModuleNotFoundError"

- Ejecuta: `pip install -r requirements.txt`
- Verifica que el entorno virtual esté activado

### La aplicación no se actualiza

- Presiona `R` en el navegador para recargar
- O usa el botón "Rerun" en la esquina superior derecha

### Puerto 8501 en uso

- Streamlit usa el puerto 8501 por defecto
- Para usar otro puerto: `streamlit run app.py --server.port 8502`

## 📝 Notas

- Esta aplicación replica **exactamente** las funcionalidades del cliente Next.js
- Usa los **mismos endpoints** del API Spring Boot
- Mantiene la **misma lógica de negocio** y validaciones
- Compatible con el **mismo backend** sin modificaciones

### ⭐ Nuevas Funcionalidades (v1.1.0)

Implementadas el **9 de Noviembre, 2025**:

**1. Búsqueda de Animales por Peso Mínimo**

- Endpoint: `GET /animals/search/by-weight?min_weight={valor}`
- Retorna animales con peso mayor o igual al especificado
- Ordenados de mayor a menor peso

**2. Búsqueda de Animales por Nombre**

- Endpoint: `GET /animals/search/by-name?name={texto}`
- Búsqueda parcial y case-insensitive
- Ejemplo: "león" encuentra "León", "león", "LEÓN"

**3. Vista Maestro-Detalle de Habitats**

- Endpoint: `GET /habitats/{id}/with-animals`
- Muestra un habitat específico con todos sus animales
- Incluye estadísticas completas

**4. Todos los Habitats con Animales**

- Endpoint: `GET /habitats/with-animals`
- Muestra todos los habitats con sus animales asociados
- Vista expandible por habitat

## 👨‍💻 Desarrollo

Para agregar nuevas funcionalidades:

1. Añade funciones en `api/client.py` para nuevos endpoints
2. Crea vistas en `views/` siguiendo el patrón existente
3. Actualiza `app.py` para incluir la navegación

## 🆘 Soporte

Si encuentras algún problema:

1. Verifica que el API esté corriendo
2. Revisa los logs en la terminal de Streamlit
3. Verifica la consola del navegador (F12)

---

**Desarrollado con ❤️ usando Streamlit y Python**
