from django.db import models


class Cliente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    dni = models.CharField(max_length=8, unique=True)
    telefono = models.CharField(max_length=15)
    direccion = models.TextField()
    email = models.EmailField()
    fecha_nacimiento = models.DateField()
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='categorias/', null=True, blank=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    # 🔥 NUEVO CAMPO (DESCUENTO)
    precio_anterior = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    stock = models.IntegerField(default=0)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    es_destacado = models.BooleanField(default=False)

    # 🔥 FUNCIÓN PARA CALCULAR DESCUENTO
    def descuento_porcentaje(self):
        if self.precio_anterior and self.precio_anterior > self.precio:
            return round(((self.precio_anterior - self.precio) / self.precio_anterior) * 100)
        return 0

    def __str__(self):
        return self.nombre
