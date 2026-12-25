from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    descricao: str | None = None
    preco: float
    quantidade: int = 0

class ProdutoResponse(ProdutoCreate):
    id: int

    class Config:
        from_attributes = True

class ProdutoUpdate(BaseModel):
    nome: str | None = None
    descricao: str | None = None
    preco: float | None = None
    quantidade: int | None = None
    