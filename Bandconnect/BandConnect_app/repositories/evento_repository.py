from typing import List, Optional
from BandConnect_app.models import Evento

class EventoRepository:

    def get_all (self) -> List[Evento]:
        return Evento.objects.all()

    def filter_by_id (self, id:int) -> Optional[Evento]:
        try:
            return Evento.objects.get(id=id)
        except Evento.DoesNotExist:
            return None
        
    def delete (self, evento:Evento):
        return evento.delete()
    
    def create (
            self,
            banda,
            fecha,
            lugar,
            ciudad,
            entradas,
        ) -> Evento:
        return Evento.objects.create(
            banda=banda,
            fecha=fecha,
            lugar=lugar,
            ciudad=ciudad,
            entradas=entradas,
        )
    
    def update(
            self,
            evento:Evento,
            banda,
            fecha,
            lugar,
            ciudad,
            entradas,
        ):
            evento.banda=banda
            evento.fecha=fecha
            evento.lugar=lugar
            evento.ciudad=ciudad
            evento.entradas=entradas
            evento.save()
