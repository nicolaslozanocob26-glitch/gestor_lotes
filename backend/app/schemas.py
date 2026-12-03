
from pydantic import BaseModel, Field

class CultivoNuevo(BaseModel):
    nombre_cultivo: str = Field(min_length=1, max_length=100)
    area_cultivo: int = Field(ge=1, le=10000)
    descripcion: str = Field(min_length=1, max_length=100)
    cantidad_semillas: int = Field(ge=1, le=100000)


class Cultivo(CultivoNuevo):
    id: int
