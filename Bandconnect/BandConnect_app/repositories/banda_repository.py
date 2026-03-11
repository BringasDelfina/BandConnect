from typing import List, Optional
from BandConnect_app.models import Banda

class BandaRepository:

    def get_all (self) -> List[Banda]:
        return Banda.objects.all()

    def filter_by_id (self, id:int) -> Optional[Banda]:
        # return Banda.objects.filter(id=id).first()
        try:
            return Banda.objects.get(id=id)
        except Banda.DoesNotExist:
            return None
        
    def delete(self, banda: Banda):
        banda.delete()


    
    def create(self, nombre, genero, integrantes, imagen=None):
        Banda.objects.create(
            nombre=nombre,
            genero=genero,
            integrantes=integrantes,
            imagen=imagen
    )

    
    def update(
            self,
            banda:Banda,
            nombre: str,
            genero: str,
            integrantes: str,
            imagen: Optional[str] = None,
        ):
            banda.nombre=nombre
            banda.genero=genero
            banda.integrantes=integrantes
            banda.imagen=imagen
            banda.save()
    
    def get_by_id(self, id: int) -> Optional[Banda]:
        try:
            return Banda.objects.get(pk=id)
        except Banda.DoesNotExist:
            return None









