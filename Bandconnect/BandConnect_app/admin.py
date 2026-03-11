from django.contrib import admin
from .models import Banda, Evento, Comentario, Entrada, Valoracion

admin.site.register(Banda)
admin.site.register(Evento)
admin.site.register(Comentario)
admin.site.register(Entrada)
admin.site.register(Valoracion)