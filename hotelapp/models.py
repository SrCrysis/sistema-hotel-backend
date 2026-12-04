from django.db import models

str_habilitado = "Habilitado"
str_fecha_creacion = "Fecha de creación"
str_fecha_actualizacion = "Fecha de actualización"
str_codigo = "Código"
str_nombre = "Nombre"
str_descripcion = "Descripción"
str_www = "WWW"
str_email = "Correo electrónico"
str_telefono = "Teléfono"
str_fecha_nac = "Fecha de nacimiento"


# ---------------------------------------------------------------------------
# Geografía (países, regiones, provincias, comunas y direcciones)
# ---------------------------------------------------------------------------

class Pais(models.Model):
    nombre = models.CharField("País", max_length=50)
    nacionalidad = models.CharField("Nacionalidad", max_length=30, blank=True)
    iso_2 = models.CharField("ISO 2", max_length=2)
    iso_3 = models.CharField("ISO 3", max_length=3)
    habilitado = models.BooleanField(str_habilitado, default=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "País"
        verbose_name_plural = "Países"
        db_table_comment = "Países del mundo, para asociar a la nacionalidad de los huéspedes."


class Region(models.Model):
    codigo = models.CharField(str_codigo, max_length=2)
    region = models.CharField("Región", max_length=60)
    habilitado = models.BooleanField(str_habilitado, default=True)

    def __str__(self):
        return self.region

    class Meta:
        verbose_name = "Región"
        verbose_name_plural = "Regiones"
        db_table_comment = "Regiones de Chile, data de SUBDERE."


class Provincia(models.Model):
    codigo = models.CharField(str_codigo, max_length=3)
    provincia = models.CharField("Provincia", max_length=50)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, verbose_name="Región")
    habilitado = models.BooleanField(str_habilitado, default=True)

    def __str__(self):
        return self.provincia

    class Meta:
        verbose_name = "Provincia"
        verbose_name_plural = "Provincias"
        db_table_comment = "Provincias de Chile, data de SUBDERE. Pertenece a una región específica."


class Comuna(models.Model):
    codigo = models.CharField(str_codigo, max_length=5)
    comuna = models.CharField("Comuna", max_length=60)
    provincia = models.ForeignKey(Provincia, on_delete=models.CASCADE, verbose_name="Provincia")
    habilitado = models.BooleanField(str_habilitado, default=True)

    def __str__(self):
        return self.comuna

    class Meta:
        verbose_name = "Comuna"
        verbose_name_plural = "Comunas"
        db_table_comment = "Comunas de Chile, data de SUBDERE. Pertenece a una provincia específica."


class Direccion(models.Model):
    comuna = models.ForeignKey(Comuna, on_delete=models.CASCADE, verbose_name="Comuna")
    calle = models.CharField("Calle", max_length=100, null=True, blank=True)
    numero = models.CharField("Número", max_length=10, null=True, blank=True)
    departamento = models.CharField("Dpto/Oficina", max_length=10, null=True, blank=True)
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        partes = [self.calle, self.numero, self.departamento]
        detalle = " ".join(p for p in partes if p)
        return f"{detalle}, {self.comuna}" if detalle else str(self.comuna)

    class Meta:
        verbose_name = "Dirección"
        verbose_name_plural = "Direcciones"
        db_table_comment = "Direcciones asociadas a hoteles y huéspedes. Pertenece a una comuna."


# ---------------------------------------------------------------------------
# Hotel y catálogos de habitaciones
# ---------------------------------------------------------------------------

class Hotel(models.Model):
    nombre = models.CharField(str_nombre, max_length=50)
    web = models.URLField(str_www, null=True, blank=True)
    correo = models.EmailField(str_email, null=True, blank=True)
    telefono = models.CharField(str_telefono, max_length=15, null=True, blank=True)
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Dirección"
    )
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Hotel"
        verbose_name_plural = "Hoteles"
        db_table_comment = "Datos del hotel (sede) al que pertenecen las habitaciones y huéspedes."


class TipoHabitacion(models.Model):
    nombre = models.CharField(str_nombre, max_length=30)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True, blank=True)
    capacidad = models.PositiveSmallIntegerField("Capacidad (personas)", default=1)
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Tipo de habitación"
        verbose_name_plural = "Tipos de habitación"
        db_table_comment = "Tipos de habitación (simple, doble, suite, etc.) asociados a las habitaciones."


class EstadoHabitacion(models.Model):
    estado = models.CharField("Estado", max_length=30)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True, blank=True)
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return self.estado

    class Meta:
        verbose_name = "Estado de habitación"
        verbose_name_plural = "Estados de habitación"
        db_table_comment = "Estado físico de las habitaciones (operativa, en mantención, etc.)."


class UbicacionHabitacion(models.Model):
    codigo = models.CharField(str_codigo, max_length=15)
    ubicacion = models.CharField("Ubicación", max_length=50)
    descripcion = models.CharField(str_descripcion, max_length=255, null=True, blank=True)
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.codigo} - {self.ubicacion}"

    class Meta:
        verbose_name = "Ubicación de habitación"
        verbose_name_plural = "Ubicaciones de habitación"
        db_table_comment = "Ubicación física de las habitaciones dentro del hotel (piso o ala)."


# ---------------------------------------------------------------------------
# Huéspedes, habitaciones y reservas
# ---------------------------------------------------------------------------

class Huesped(models.Model):
    nombre = models.CharField("Nombre", max_length=100)
    apellido = models.CharField("Apellido", max_length=100)
    rut = models.CharField("RUT", max_length=12, null=True, blank=True)
    email = models.EmailField(str_email)
    telefono = models.CharField(str_telefono, max_length=20)
    nacionalidad = models.ForeignKey(
        Pais, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Nacionalidad"
    )
    fecha_nacimiento = models.DateField(str_fecha_nac, null=True, blank=True)
    direccion = models.ForeignKey(
        Direccion, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Dirección"
    )
    hotel = models.ForeignKey(
        Hotel, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Hotel"
    )
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Huésped"
        verbose_name_plural = "Huéspedes"
        db_table_comment = "Datos de los huéspedes que realizan reservas en el hotel."


class Habitacion(models.Model):
    numero = models.CharField("Número", max_length=10)
    tipo = models.ForeignKey(TipoHabitacion, on_delete=models.CASCADE, verbose_name="Tipo")
    estado = models.ForeignKey(EstadoHabitacion, on_delete=models.CASCADE, verbose_name="Estado")
    ubicacion = models.ForeignKey(UbicacionHabitacion, on_delete=models.CASCADE, verbose_name="Ubicación")
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, verbose_name="Hotel")
    precio_noche = models.DecimalField("Precio por noche", max_digits=10, decimal_places=2)
    disponible = models.BooleanField("Disponible", default=True)
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"Habitacion {self.numero}"

    class Meta:
        verbose_name = "Habitación"
        verbose_name_plural = "Habitaciones"
        db_table_comment = "Habitaciones del hotel con su tipo, estado, ubicación, precio y disponibilidad."


class Reserva(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
        ('finalizada', 'Finalizada'),
    ]

    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE, verbose_name="Habitación")
    huesped = models.ForeignKey(Huesped, on_delete=models.CASCADE, verbose_name="Huésped")
    fecha_reserva = models.DateTimeField("Fecha de reserva", auto_now_add=True)
    fecha_entrada = models.DateField("Fecha de entrada")
    fecha_salida = models.DateField("Fecha de salida")
    fecha_checkout = models.DateTimeField("Fecha de check-out", null=True, blank=True)
    estado = models.CharField("Estado", max_length=20, choices=ESTADOS, default='pendiente')
    habilitado = models.BooleanField(str_habilitado, default=True)
    created_at = models.DateTimeField(str_fecha_creacion, auto_now_add=True)
    updated_at = models.DateTimeField(str_fecha_actualizacion, auto_now=True)

    def __str__(self):
        return f"Reserva {self.id} - {self.huesped}"

    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        db_table_comment = "Reservas de habitaciones realizadas por los huéspedes."
