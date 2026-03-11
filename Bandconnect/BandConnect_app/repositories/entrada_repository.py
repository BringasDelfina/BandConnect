from typing import List, Optional
from BandConnect_app.models import Entrada

class EntradaRepository:
    
    def get_all(self) -> List[Entrada]:
        return Entrada.objects.all()

    def filter_by_id(self, id: int) -> Optional[Entrada]:
        try:
            return Entrada.objects.get(id=id)
        except Entrada.DoesNotExist:
            return None

    def delete(self, entrada: Entrada):
        return entrada.delete()

    def create(
            self,
            evento,
            comprador,
            cantidad: int,
            precio_total: float,
        ) -> Entrada:
        return Entrada.objects.create(
            evento=evento,
            comprador=comprador,
            cantidad=cantidad,
            precio_total=precio_total,
        )

    def update(
            self,
            entrada: Entrada,
            cantidad: int,
            precio_total: float,
        ):
            entrada.cantidad = cantidad
            entrada.precio_total = precio_total
            entrada.save()