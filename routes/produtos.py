from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from database.connection import get_db
from models.produto import Produto
from schemas.produto import ProdutoCreate, ProdutoResponse

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"]
    )

@router.post("/", response_model=ProdutoResponse, status_code=201)
def criar_produto(
    produto: ProdutoCreate,
    db: Session = Depends(get_db)
):
    
    novo_produto = Produto(**produto.model_dump())

    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)

    return novo_produto
