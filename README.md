# Sistema de Gestión para Tienda de Cómics "Nadie se salva solo"

## Descripción del Proyecto

**"Nadie se salva solo"** es una pequeña tienda de cómics ubicada en San Telmo que ha decidido expandir su negocio al mundo digital. Este proyecto implementa el núcleo lógico de su nueva tienda online, desarrollado como un sistema backend eficiente para la gestión de inventario de productos, procesamiento de pedidos de clientes y otras funcionalidades clave.

El sistema no requiere interfaz gráfica, ya que el objetivo es construir el "motor" que gestionará las operaciones principales de la tienda. El éxito del proyecto depende de la eficiencia con la que el sistema pueda buscar productos, procesar pedidos y manejar la información de manera óptima.

### Características Principales

- **Gestión completa de productos**: Agregar, buscar, actualizar y eliminar productos con búsqueda optimizada por código único (SKU)
- **Procesamiento de pedidos**: Manejo de pedidos de clientes con procesamiento estricto FIFO (First In, First Out)
- **Historial de productos visitados**: Mantenimiento automático de los últimos 5 productos visitados por cada cliente
- **Categorización jerárquica**: Organización de productos en estructura de árbol (ej: Categorías -> Cómics -> DC Comics -> Batman)
- **Gestión de clientes**: Administración completa de información de clientes
- **Sistema de estadísticas**: Reportes y análisis del estado de la tienda
- **Persistencia de datos**: Carga y guardado de información en formato JSON

## Requisitos del Sistema

- **Python**: 3.11 o superior
- **Sistema Operativo**: Windows, Linux, macOS
- **Dependencias**: Ninguna biblioteca externa requerida (utiliza únicamente la biblioteca estándar de Python)

## Instalación y Ejecución

### 1. Descarga del Proyecto
```bash
# Opción A: Clonar desde GitHub
git clone https://github.com/teoqueteo/Trabajo-pr-ctico-N-5---Laboratorio-de-Algoritmos-y-Estructuras-de-Datos.git
cd nadie-se-salva-solo

# Opción B: Descargar y extraer el archivo ZIP
# Extraer en la carpeta deseada
```

### 2. Ejecución del Sistema
```bash
# Ejecutar el programa principal
python main.py
```

### 3. Navegación del Sistema
Al ejecutar el programa, aparecerá el menú principal con las siguientes opciones:

```
MAIN MENU:
1.  Product Management
2.  Customer Management  
3.  Order Management
4.  Recently Viewed Products
5.  Category Navigation
6.  Store Statistics
7.  Data Management
0.  Exit
```

### 4. Archivos de Datos Disponibles
- **store_data.json**: Dataset por defecto (25 productos, 5 clientes, 37 categorías)
- **mega_store_data.json**: Dataset ampliado (125 productos, 25 clientes, 134 categorías)

## Estructura del Proyecto

```
nadie-se-salva-solo/
├── main.py                    # Programa principal con interfaz de menús
├── store.py                   # Clase principal Store que integra toda la funcionalidad
├── store_data.json            # Archivo de datos por defecto
├── mega_store_data.json       # Archivo de datos ampliado para pruebas
├── PEP-8.md                   # Guía de estilo de código
├── README.md                  # Este mismo archivo, que explica el proyecto
├── algorithm_classes/         # Implementaciones de estructuras de datos
│   ├── __init__.py
│   ├── hash_table.py         # Tabla hash con linear probing
│   ├── queue.py              # Cola FIFO para procesamiento de pedidos
│   ├── stack.py              # Pila LIFO para historial de productos
│   └── category_tree.py      # Árbol N-ario para categorías jerárquicas
└── auxiliary_classes/         # Clases de datos principales
    ├── __init__.py
    ├── product.py            # Clase Product
    ├── customer.py           # Clase Customer
    └── order.py              # Clase Order
```

## Decisiones de Diseño

Esta sección justifica el uso de cada estructura de datos principal para cada requerimiento funcional, basándose en criterios de eficiencia computacional y adecuación al problema.

### 1. Gestión de Productos - Tabla Hash

**Requerimiento**: Búsqueda eficiente de productos por código único (SKU), con operaciones de agregar, actualizar y eliminar.

**Estructura de Datos Elegida**: Tabla Hash con Linear Probing

**Justificación**:
- **Complejidad temporal O(1)** para búsquedas por SKU en el caso promedio
- **Operaciones CRUD eficientes**: Inserción, búsqueda, actualización y eliminación en tiempo constante
- **Manejo de colisiones**: Linear probing garantiza que siempre se encuentre un espacio disponible
- **Factor de carga controlado**: Redimensionamiento automático cuando se alcanza el 70% de ocupación
- **Uso de memoria optimizado**: No requiere estructuras adicionales complejas

**Implementación específica**:
- Función hash basada en el código SKU del producto
- Resolución de colisiones mediante sondeo lineal
- Redimensionamiento dinámico para mantener eficiencia

### 2. Procesamiento de Pedidos - Cola (Queue)

**Requerimiento**: Procesar pedidos estrictamente en el orden que fueron recibidos (FIFO - First In, First Out).

**Estructura de Datos Elegida**: Cola implementada con Lista Enlazada

**Justificación**:
- **Garantía de orden FIFO**: El primer pedido en llegar es el primero en ser procesado
- **Operaciones eficientes**: Enqueue y Dequeue en O(1)
- **Escalabilidad**: No hay límite predefinido en el número de pedidos pendientes
- **Justicia en el servicio**: Garantiza que ningún cliente sea postergado indefinidamente
- **Memoria dinámica**: Solo utiliza la memoria necesaria para los pedidos pendientes

**Implementación específica**:
- Nodos enlazados para permitir crecimiento dinámico
- Punteros head y tail para operaciones O(1)
- Validación de stock en tiempo de procesamiento (no de creación)

### 3. Historial de Productos Visitados - Pila (Stack)

**Requerimiento**: Mantener historial de los últimos 5 productos visitados por cliente, con eliminación automática del más antiguo.

**Estructura de Datos Elegida**: Pila LIFO con Tamaño Máximo Limitado

**Justificación**:
- **Acceso a productos recientes**: LIFO permite acceder rápidamente a los productos visitados más recientemente
- **Limitación automática de tamaño**: Al alcanzar 5 elementos, elimina automáticamente el más antiguo
- **Operaciones O(1)**: Push y pop en tiempo constante
- **Uso de memoria controlado**: Máximo 5 productos por cliente
- **Comportamiento intuitivo**: Los productos más recientes aparecen primero en la lista

**Implementación específica**:
- Tamaño máximo configurable (establecido en 5)
- Eliminación automática del elemento más antiguo al superar el límite
- Operaciones de búsqueda y eliminación específica para gestión avanzada

### 4. Categorización Jerárquica - Árbol N-ario

**Requerimiento**: Organizar productos en estructura jerárquica de categorías (ej: Categorías -> Cómics -> DC Comics -> Batman).

**Estructura de Datos Elegida**: Árbol N-ario (CategoryTree)

**Justificación de la Evolución del Diseño**:

**Decisión Original**: B-Tree
- Inicialmente se consideró usar B-Tree como sugería el requerimiento
- Los B-Trees están optimizados para almacenamiento en disco y búsquedas de rangos

**Decisión Final**: Árbol N-ario
- **Mejor representación semántica**: Un árbol N-ario representa naturalmente las relaciones jerárquicas padre-hijo
- **Operaciones de navegación eficientes**: Recorrido de categorías y subcategorías en O(h) donde h es la altura
- **Flexibilidad**: Cada categoría puede tener cualquier número de subcategorías
- **Búsqueda de productos**: Obtención eficiente de todos los productos en una categoría incluyendo subcategorías
- **Visualización de jerarquía**: Representación natural en forma de árbol para la interfaz de usuario

**Implementación específica**:
- Nodos con referencias a padre e hijos múltiples
- Búsqueda por ruta de categoría (ej: "Comics/DC/Batman")
- Operaciones de navegación ascendente y descendente
- Estadísticas automáticas de productos por categoría

## Funcionalidades Implementadas

### Gestión de Productos
- Agregar nuevos productos con validación de categorías
- Búsqueda por SKU (O(1)) y por nombre (búsqueda parcial)
- Actualización de información: stock, precio, nombre, SKU, categoría, descripción
- Eliminación con confirmación de seguridad
- Visualización de inventario completo y productos con stock bajo

### Gestión de Clientes
- Registro de nuevos clientes con validación de email
- Búsqueda por ID y por nombre (búsqueda parcial)
- Visualización de lista completa de clientes
- Eliminación con confirmación de seguridad

### Gestión de Pedidos
- Creación de pedidos con validación de stock
- Consolidación automática de productos duplicados
- Procesamiento FIFO con deducción de stock
- Visualización de pedidos pendientes con formato de tabla
- Eliminación de pedidos específicos

### Sistema de Categorías
- Creación de categorías raíz y subcategorías
- Navegación jerárquica interactiva
- Visualización de estructura de árbol
- Eliminación segura con reubicación de productos
- Estadísticas por categoría

### Historial de Productos Visitados
- Mantenimiento automático de últimos 5 productos por cliente
- Visualización del historial con confirmaciones
- Eliminación específica de productos del historial

### Gestión de Datos
- Carga y guardado en formato JSON
- Confirmaciones de seguridad para operaciones destructivas
- Reemplazo completo de datos vs. carga incremental
- Múltiples archivos de datos disponibles

### Sistema de Salida Seguro
- Confirmaciones múltiples antes de salir
- Prompt para guardar datos antes de cerrar
- Manejo de interrupciones (Ctrl+C) con opciones de guardado
- Prevención de pérdida accidental de datos

## Ejemplos de Uso

### Búsqueda de Producto
```bash
# En el menú principal, seleccionar:
1. Product Management
2. Search Product by SKU
# Ingresar: DC001
# Resultado: Batman: Year One - $15.99 - Stock: 25
```

### Procesamiento de Pedido
```bash
# En el menú principal:
3. Order Management
1. Create New Order
# Ingresar ID de cliente: CUST0001
# Agregar productos al pedido
# El sistema valida stock y consolida duplicados automáticamente
```

### Navegación de Categorías
```bash
# En el menú principal:
5. Category Navigation
1. Browse Categories (Hierarchical)
# Navegar: Comics -> DC -> Batman
# Ver todos los productos de Batman
```

## Archivos de Datos

### store_data.json (Dataset por defecto)
- **25 productos** distribuidos en categorías de cómics, manga y coleccionables
- **5 clientes** con información completa
- **37 categorías** organizadas jerárquicamente
- Ideal para pruebas y demostración básica

### mega_store_data.json (Dataset ampliado)
- **125 productos** con amplia variedad de cómics, manga, figuras, accesorios y juegos
- **25 clientes** con historiales de productos visitados
- **134 categorías** con jerarquía profunda y completa
- Ideal para pruebas de rendimiento y demostración completa

## Referencias

1. **W3Schools.** *Data Structures and Algorithms*. https://www.w3schools.com/dsa/index.php

2. **Van Rossum, G., Warsaw, B., & Coghlan, N.** *PEP 8 – Style Guide for Python Code*. Python Software Foundation. https://pep8.org/

3. **Python Software Foundation.** *Python 3.11 Documentation*. https://docs.python.org/3.11/

---

**Desarrollado como trabajo práctico del Laboratorio de Algoritmos y Estructuras de Datos**

*Materia: Laboratorio de Algoritmos y Estructuras de Datos*  
*Año: 2025*