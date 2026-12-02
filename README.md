# Sistema de Gestion de Restaurantes

Aplicacion web full-stack desarrollada para la administracion integral de un directorio de restaurantes. El sistema esta construido sobre una arquitectura en capas utilizando FastAPI en el backend, motor de plantillas Jinja2 para el renderizado del lado del servidor y Google Cloud Firestore como base de datos NoSQL en la nube.

---

## Tabla de Contenidos

1. Descripcion General y Arquitectura
2. Stack Tecnologico
3. Estructura de Directorios
4. Modelo de Datos y Validaciones
5. Funcionalidades Implementadas
6. Endpoints del Sistema (Frontend y API)
7. Configuracion del Entorno y Firebase
8. Guia de Instalacion y Despliegue Local
9. Poblado de Base de Datos (Scripts)

---

## 1. Descripcion General y Arquitectura

El proyecto implementa el patron de arquitectura limpia dividido en capas de responsabilidad unica:

* **Capa de Presentacion (Templates / Static):** Interfaz de usuario construida con HTML5 y CSS3, utilizando herencia de plantillas mediante Jinja2 para mantener consistencia visual entre vistas.
* **Capa de Enrutamiento (Main / API):** Gestiona las peticiones HTTP entrantes, valida los datos de formularios y consultas, y redirige las respuestas hacia el cliente.
* **Capa de Dominio (Schemas):** Define los contratos de datos, tipos estrictos y reglas de negocio mediante modelos de Pydantic.
* **Capa de Servicios (Services):** Contiene la logica de negocio, transformacion de datos y algoritmos de filtrado en memoria.
* **Capa de Repositorio y Core (Repositories / Core):** Administra la comunicacion directa con la SDK de Firebase Admin y el cliente de Google Cloud Firestore.

---

## 2. Stack Tecnologico

* **Lenguaje:** Python 3.10+
* **Framework Web:** FastAPI
* **Servidor ASGI:** Uvicorn
* **Validacion de Datos:** Pydantic v2 y Pydantic Settings
* **Motor de Plantillas:** Jinja2
* **Procesamiento de Formularios:** Python-Multipart
* **Base de Datos:** Google Cloud Firestore (Produccion)
* **SDK de Nube:** Firebase Admin SDK

---

## 3. Estructura de Directorios

```text
sprint/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── restaurants.py       # Endpoints RESTful en formato JSON
│   ├── core/
│   │   ├── config.py                # Variables de entorno y configuracion global
│   │   └── firebase.py              # Inicializacion de credenciales y cliente db
│   ├── domain/
│   │   └── schemas.py               # Modelos Pydantic (Create, Update, Response)
│   ├── repositories/
│   │   └── restaurant_repository.py # Operaciones atomicas directas a Firestore
│   ├── services/
│   │   └── restaurant_service.py    # Logica de negocio, excepciones y filtros
│   └── main.py                      # Configuracion de FastAPI y rutas de vistas HTML
├── scripts/
│   └── seed.py                      # Script automatizado de reinicio y carga de datos
├── secrets/
│   └── service-account.json         # Llave privada de Google Cloud (Ignorada en Git)
├── static/
│   └── css/
│       └── styles.css               # Hojas de estilo globales
├── templates/
│   ├── base.html                    # Plantilla maestra con barra de navegacion
│   ├── index.html                   # Vista principal con cuadricula y barra de filtros
│   ├── restaurant_detail.html       # Vista detallada de un registro individual
│   ├── restaurant_edit.html         # Formulario pre-cargado para actualizacion
│   └── restaurant_form.html         # Formulario de creacion de nuevos registros
├── requirements.txt                 # Lista de dependencias del proyecto
└── README.md                        # Documentacion tecnica
```

---

## 4. Modelo de Datos y Validaciones

Los documentos almacenados en la coleccion `restaurants` de Firestore siguen una estructura estricta validada antes de su escritura o lectura:

| Campo | Tipo de Dato | Restricciones / Reglas | Descripcion |
| :--- | :--- | :--- | :--- |
| `id` | String | Generado por Firestore | Identificador unico del documento. |
| `name` | String | Min: 1, Max: 100 caracteres | Nombre comercial del establecimiento. |
| `category` | String | Min: 1, Max: 50 caracteres | Tipo de cocina o giro del restaurante. |
| `city` | String | Min: 1, Max: 50 caracteres | Ubicacion geografica (ciudad). |
| `price` | Integer | Rango: 1 a 5 | Nivel de costo representado visualmente con signos de dolar. |
| `photoUrl` | String (Opcional)| URL valida o cadena vacia | Enlace directo a la fotografia del establecimiento. |
| `rating` | Float | Rango: 0.0 a 5.0 (Paso 0.1) | Calificacion promedio del lugar con soporte decimal. |
| `numRatings`| Integer | Valor por defecto: 0 | Contador historico de evaluaciones recibidas. |

---

## 5. Funcionalidades Implementadas

### Ciclo CRUD Completo
* **Creacion:** Formulario web con validacion en cliente (HTML5) y servidor (Pydantic) que inserta nuevos documentos en Firestore asignando automaticamente el ID generado al cuerpo del documento.
* **Lectura:** Visualizacion en formato de cuadricula responsiva en la ruta raiz y vista de detalle individual con renderizado dinamico de precios y calificaciones.
* **Actualizacion:** Carga de datos existentes en un formulario de edicion que aplica actualizaciones parciales (`exclude_unset=True`) sin sobrescribir campos no modificados.
* **Eliminacion:** Borrado fisico de documentos en Firestore mediante peticiones POST seguras con redireccion automatica.

### Sistema de Filtrado Multicriterio
La vista principal incorpora un motor de busqueda independiente y combinable a traves de parametros de consulta (Query Parameters):
* **Filtro por Categoria y Ciudad:** Realiza coincidencias parciales e insensibles a mayusculas y minusculas (case-insensitive).
* **Filtro por Precio:** Evalua coincidencias exactas dentro del rango numerico permitido, ignorando cadenas vacias para permitir busquedas de un solo parametro.

### Gestion de Multimedia
Soporte para imagenes externas mediante URL. En caso de que un registro carezca de enlace fotografico, el motor de plantillas asigna automaticamente una imagen de respaldo (placeholder) para preservar la integridad del diseno.

---

## 6. Endpoints del Sistema

### Rutas de Interfaz Web (HTML)

| Metodo | Ruta | Descripcion |
| :--- | :--- | :--- |
| `GET` | `/` | Renderiza la pagina principal. Acepta parametros opcionales `?category=`, `?city=` y `?price=`. |
| `GET` | `/form` | Muestra el formulario vacio para registrar un nuevo restaurante. |
| `POST` | `/restaurants/add` | Procesa los datos del formulario de creacion y redirige a `/`. |
| `GET` | `/restaurants/{id}` | Muestra la ficha tecnica completa de un restaurante especifico. |
| `GET` | `/restaurants/{id}/edit` | Muestra el formulario de edicion con los datos actuales del registro. |
| `POST` | `/restaurants/{id}/edit` | Procesa la actualizacion de datos y redirige a `/restaurants/{id}`. |
| `POST` | `/restaurants/{id}/delete` | Elimina el registro de la base de datos y redirige a `/`. |

### Rutas de Diagnostico y API

| Metodo | Ruta | Descripcion |
| :--- | :--- | :--- |
| `GET` | `/health` | Endpoint de verificacion de estado del servidor. Retorna `{"status": "ok"}`. |
| `GET` | `/docs` | Documentacion interactiva autogenerada por Swagger UI para los endpoints de la API. |

---

## 7. Configuracion del Entorno y Firebase

Para conectar la aplicacion con Google Cloud Firestore en modo produccion:

1. Acceder a la consola de Firebase y seleccionar el proyecto correspondiente.
2. Navegar a **Configuracion del proyecto > Cuentas de servicio**.
3. Generar una nueva clave privada en formato JSON.
4. Renombrar el archivo descargado a `service-account.json`.
5. Colocar el archivo dentro de la carpeta `secrets/` en la raiz del proyecto.
6. Verificar que `app/core/firebase.py` apunte correctamente a `secrets/service-account.json` y que no existan variables de entorno apuntando a emuladores locales (`FIRESTORE_EMULATOR_HOST`).

Nota de seguridad: Asegurarse de incluir la carpeta `secrets/` dentro del archivo `.gitignore` para evitar la exposicion de credenciales en repositorios publicos.

---

## 8. Guia de Instalacion y Despliegue Local

Siga estos pasos en su terminal para ejecutar el proyecto en un entorno local:

1. **Posicionar la terminal en el directorio raiz del proyecto:**
   ```bash
   cd ruta/al/proyecto/sprint
   ```

2. **Crear un entorno virtual aislado:**
   ```bash
   python -m venv env
   ```

3. **Activar el entorno virtual:**
   * En Windows (CMD / PowerShell):
     ```bash
     env\Scripts\activate
     ```
   * En Linux o macOS:
     ```bash
     source env/bin/activate
     ```

4. **Instalar las dependencias requeridas:**
   ```bash
   pip install fastapi uvicorn jinja2 python-multipart firebase-admin pydantic pydantic-settings
   ```

5. **Ejecutar el servidor de aplicaciones:**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Verificar el funcionamiento:**
   Abrir un navegador web e ingresar a `http://127.0.0.1:8000`.

---

## 9. Poblado de Base de Datos (Scripts)

El proyecto incluye un script de utilidad disenado para inicializar o restaurar la coleccion de restaurantes en Firestore con un conjunto de 10 registros de prueba preconfigurados con imagenes, ubicaciones y calificaciones decimales.

Para ejecutar el script de carga:

```bash
python -m scripts.seed
```

Advertencia: La ejecucion de este comando eliminara todos los documentos existentes dentro de la coleccion `restaurants` antes de insertar los nuevos registros para evitar duplicidad de informacion.