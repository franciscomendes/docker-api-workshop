from pydantic import BaseModel, ConfigDict, Field


class TareaCrear(BaseModel):
    titulo: str = Field(min_length=1, max_length=200, examples=["Aprender Docker"])


class TareaActualizar(BaseModel):
    titulo: str | None = Field(default=None, min_length=1, max_length=200)
    completada: bool | None = None


class TareaSalida(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    completada: bool
