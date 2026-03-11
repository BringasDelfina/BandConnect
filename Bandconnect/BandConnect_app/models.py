from django.db import models
from django.contrib.auth.models import User


class Banda(models.Model):
    GENEROS = [
        ('rock', 'Rock'),
        ('pop', 'Pop'),
        ('metal', 'Metal'),
        ('jazz', 'Jazz'),
        ('indie', 'Indie'),
        ('electrónica', 'Electrónica'),
        ('rap', 'Rap'),
        ('otros', 'Otros'),
    ]
    genero = models.CharField(max_length=50, choices=GENEROS, default='otros')  
    nombre = models.CharField(max_length=100)
    integrantes = models.CharField(help_text="Lista de integrantes", max_length=255)
    imagen = models.ImageField(upload_to='bandas/', null=True, blank=True)
    
    def __str__(self):
        return self.nombre


class Evento(models.Model):
    banda = models.ForeignKey(Banda, on_delete=models.CASCADE, related_name='eventos')
    fecha = models.DateField()
    hora = models.TimeField()  
    lugar = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)
    entradas = models.PositiveIntegerField()
    es_gratuito = models.BooleanField(default=False)
    precio = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.banda.nombre} en {self.lugar} ({self.ciudad})"


class Comentario(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.autor.username} en {self.evento}"


class Entrada(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='entradas_vendidas')
    comprador = models.ForeignKey(User, on_delete=models.CASCADE, related_name='entradas')
    cantidad = models.PositiveIntegerField(default=1)
    fecha_compra = models.DateTimeField(auto_now_add=True)
    precio_total = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.cantidad} entradas para {self.evento} compradas por {self.comprador.username}"


class Valoracion(models.Model):
    banda = models.ForeignKey(Banda, on_delete=models.CASCADE, related_name='valoraciones')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    puntuacion = models.PositiveIntegerField(default=1)
    comentario = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('banda', 'usuario')  # Evita valoraciones duplicadas

    def __str__(self):
        return f"{self.usuario.username} calificó {self.banda.nombre} con {self.puntuacion}/5"
