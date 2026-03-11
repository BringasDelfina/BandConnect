from typing import List, Optional
from BandConnect_app.models import Valoracion

class ValoracionRepository:
    
    def get_all(self) -> List[Valoracion]:
        return Valoracion.objects.all()

    def filter_by_id(self, id: int) -> Optional[Valoracion]:
        try:
            return Valoracion.objects.get(id=id)
        except Valoracion.DoesNotExist:
            return None

    def delete(self, valoracion: Valoracion):
        return valoracion.delete()

    def create(
            self,
            banda,
            usuario,
            puntuacion: int,
            comentario: str,
        ) -> Valoracion:
        return Valoracion.objects.create(
            banda=banda,
            usuario=usuario,
            puntuacion=puntuacion,
            comentario=comentario,
        )

    def update(
            self,
            valoracion: Valoracion,
            puntuacion: int,
            comentario: str,
        ):
            valoracion.puntuacion = puntuacion
            valoracion.comentario = comentario
            valoracion.save()