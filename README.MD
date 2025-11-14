# Sistema de Gestión de Inventario (Django)

Este proyecto es una aplicación web de gestión de inventario desarrollada con el framework **Django**, utilizando **Bootstrap 5** para el frontend. Permite la administración de productos y servicios, control de stock y generación de reportes básicos.

##  Características Principales

* **Autenticación de Usuarios:** Registro, Login y Logout.
* **Roles de Usuario:** Define el acceso y permisos:
    * **admin:** Acceso completo (CRUD de Productos y Servicios, Reportes).
    * **staff:** Solo puede visualizar listas y reportes.
    * **viewer:** Solo puede visualizar listas y reportes.
* **Gestión de Productos:** CRUD (Crear, Leer, Actualizar, Eliminar) con control de stock.
* **Gestión de Servicios:** CRUD (Crear, Leer, Actualizar, Eliminar).
* **Reportes Básicos:** Resumen de totales y detalle de productos/servicios.

## 🚀 Puesta en Marcha

Sigue estos pasos para instalar y ejecutar el proyecto en tu máquina local.

### 1. Requisitos

* Python 3.x
* PIP (Administrador de paquetes de Python)

### 2. Instalación

1.  **Clonar/Descargar el Repositorio** (o colocar los archivos en una carpeta).
2.  **Crear y Activar un Entorno Virtual** (opcional pero recomendado):
    ```bash
    python -m venv env
    # Windows
    .\env\Scripts\activate
    # Linux/macOS
    source env/bin/activate
    ```
3.  **Instalar Dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuración y Ejecución

1.  **Aplicar Migraciones:** Crea la base de datos y las tablas iniciales.
    ```bash
    python manage.py migrate
    ```

2.  **Crear un Superusuario (Administrador Inicial):** Necesario para acceder a las funciones administrativas. **Asegúrate de asignar el rol 'admin'** (si tu modelo lo requiere en la consola, aunque el formulario de registro te permite elegirlo).
    ```bash
    python manage.py createsuperuser
    # Opcionalmente, para crear un usuario de prueba con rol 'admin' directamente en el formulario de registro:
    # Registra un nuevo usuario en la ruta /register y verifica que su campo 'role' en la base de datos sea 'admin'.
    ```

3.  **Iniciar el Servidor de Desarrollo:**
    ```bash
    python manage.py runserver
    ```

4.  **Acceder a la Aplicación:** Abre tu navegador y ve a `http://127.0.0.1:8000/`

##  Uso Básico

### Autenticación y Roles

1.  **Registro:** Accede a `/register/` para crear una nueva cuenta. Asegúrate de elegir el rol apropiado (`admin`, `staff`, o `viewer`).
2.  **Login:** Accede a `/login/` para iniciar sesión.

| Rol | Productos | Servicios | Reportes |
| :--- | :--- | :--- | :--- |
| **admin** | CRUD completo | CRUD completo | Acceso |
| **staff/viewer** | Listar y Ver | Listar y Ver | Acceso |

### Gestión de Productos (Solo Admin)

* **Listar:** `/productos/`
* **Crear:** Desde la página de listar, haz clic en "Nuevo Producto" (si eres admin).

### Gestión de Servicios (Solo Admin)

* **Listar:** `/servicios/`
* **Crear:** Desde la página de listar, haz clic en "Nuevo Servicio" (si eres admin).

### Reportes

* **Ver Reportes:** `/reportes/` (Visible para todos los usuarios autenticados). Muestra el total de productos, servicios y la suma total del stock.