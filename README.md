# Sistema de Hotel - Backend

Proyecto backend desarrollado en Python + Django para la gestión de un sistema de hotel.

- **Evaluación 1:** base técnica del proyecto (repositorio, ambiente virtual y núcleo Django).
- **Evaluación 2:** modelo de datos con MariaDB, API REST con Django REST Framework y CRUD completo.

Desarrollado y probado con Python 3.14, Django 6.1 y MariaDB.

## Requisitos previos

- Python 3 y `pip`
- MariaDB (servidor en ejecución)
- Librerías del sistema para compilar `mysqlclient`:

Fedora / Nobara:

```bash
sudo dnf install mariadb-server mariadb-devel gcc python3-devel pkgconf-pkg-config
sudo systemctl enable --now mariadb
```

Debian / Ubuntu:

```bash
sudo apt install mariadb-server libmariadb-dev build-essential python3-dev pkg-config
```

## Instalación y ejecución

1. Clonar el repositorio:

```bash
   git clone <URL-del-repositorio>
   cd sistema-hotel-backend
```

2. Crear la base de datos, y luego el usuario con sus permisos, con los scripts SQL incluidos:

```bash
   mysql -u root -p < sql/crear_db.sql
   mysql -u root -p < sql/crear_usuario.sql
```

3. Crear el ambiente virtual y activarlo:

```bash
   python3 -m venv .venv
   source .venv/bin/activate
```

4. Instalar dependencias:

```bash
   pip install -r requirements.txt
```

5. Crear el archivo `.env` en la raíz del proyecto (junto a `manage.py`). El '.env' se subio esta vez por requerimientos de la evaluacion. :

```
   SECRET_KEY=<clave-secreta>
   DEBUG=True
   DB_NAME=sistema_hotel
   DB_USER=sistema_hotel_user
   DB_PASSWORD=<contraseña-definida-en-crear_db.sql>
   DB_HOST=localhost
   DB_PORT=3306
```

   Para generar una `SECRET_KEY`:

```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

6. Aplicar las migraciones:

```bash
   python manage.py migrate
```

7. Ejecutar el servidor:

```bash
   python manage.py runserver
```

8. Abrir `http://127.0.0.1:8000/` (bienvenida) o `http://127.0.0.1:8000/api/` (API).

## CRUD web (vistas basadas en clases)

Además de la API REST, el sistema incluye un CRUD web hecho con vistas basadas en clases (CBV) de Django: `ListView`, `DetailView`, `CreateView`, `UpdateView` y `DeleteView` (esta última con pantalla de confirmación previa). Los formularios están en `hotelapp/forms.py` (`ModelForm` con widgets personalizados) y las rutas en `hotelapp/urls.py`. Cada entidad también permite **habilitar o deshabilitar** un registro sin borrarlo de la base de datos.

La vista pública es la página de bienvenida (`/`). El resto del sistema se navega desde el menú superior.

| Entidad | Listado | Crear | Editar | Detalle | Eliminar |
|---|---|---|---|---|---|
| Habitaciones | `/habitaciones/` | `/habitaciones/crear/` | `/habitaciones/<id>/editar/` | `/habitaciones/<id>/detalle/` | `/habitaciones/<id>/eliminar/` |
| Tipos de habitación | `/tipos-habitacion/` | `/tipos-habitacion/crear/` | `/tipos-habitacion/<id>/editar/` | `/tipos-habitacion/<id>/detalle/` | `/tipos-habitacion/<id>/eliminar/` |
| Hoteles | `/hoteles/` | `/hoteles/crear/` | `/hoteles/<id>/editar/` | `/hoteles/<id>/detalle/` | `/hoteles/<id>/eliminar/` |
| Huéspedes | `/huespedes/` | `/huespedes/crear/` | `/huespedes/<id>/editar/` | `/huespedes/<id>/detalle/` | `/huespedes/<id>/eliminar/` |
| Reservas | `/reservas/` | `/reservas/crear/` | `/reservas/<id>/editar/` | `/reservas/<id>/detalle/` | `/reservas/<id>/eliminar/` |
| Estados de habitación | `/estados-habitacion/` | `/estados-habitacion/crear/` | `/estados-habitacion/<id>/editar/` | `/estados-habitacion/<id>/detalle/` | `/estados-habitacion/<id>/eliminar/` |
| Ubicaciones de habitación | `/ubicaciones-habitacion/` | `/ubicaciones-habitacion/crear/` | `/ubicaciones-habitacion/<id>/editar/` | `/ubicaciones-habitacion/<id>/detalle/` | `/ubicaciones-habitacion/<id>/eliminar/` |
| Direcciones | `/direcciones/` | `/direcciones/crear/` | `/direcciones/<id>/editar/` | `/direcciones/<id>/detalle/` | `/direcciones/<id>/eliminar/` |

Habilitar o deshabilitar un registro se hace con el botón de la columna "Acciones" del listado, que envía un `POST` a `/<recurso>/<id>/cambiar_estado/`.

### Entidades sin CRUD web (justificación técnica)

`Pais`, `Region`, `Provincia` y `Comuna` no tienen vistas web de creación, edición ni eliminación, por estas razones:

- Son **catálogos de referencia oficiales** que se cargan una sola vez con los fixtures y no forman parte de la operación diaria del hotel.
- Sus relaciones usan `on_delete=CASCADE`: eliminar una región o una provincia desde una pantalla web borraría en cadena sus comunas, las direcciones asociadas y, a través de ellas, hoteles y huéspedes. Por eso no se exponen para modificación desde la interfaz.
- Ya cuentan con un CRUD completo mediante la **API REST** (`/api/paises/`, `/api/regiones/`, `/api/provincias/`, `/api/comunas/`) y mediante el **administrador de Django** (`/admin/`).
- Sí se utilizan desde la interfaz web: la comuna se selecciona en el formulario de Direcciones y la nacionalidad (país) en el de Huéspedes.

## Endpoints de la API

| Recurso | Lista y creación (GET, POST) | Detalle (GET, PUT, PATCH, DELETE) |
|---|---|---|
| Huéspedes | `/api/huespedes/` | `/api/huespedes/<id>/` |
| Habitaciones | `/api/habitaciones/` | `/api/habitaciones/<id>/` |
| Reservas | `/api/reservas/` | `/api/reservas/<id>/` |

En `Reserva`, los campos `habitacion` y `huesped` se envían como el `id` del registro relacionado, y las fechas en formato `AAAA-MM-DD`.
