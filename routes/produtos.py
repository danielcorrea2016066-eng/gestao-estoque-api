from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from database.connection import get_db
from models.produto import Produto
from schemas.produto import ProdutoCreate, ProdutoResponse, ProdutoUpdate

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


@router.get("/", response_model=list[ProdutoResponse])
def listar_produtos(db: Session = Depends(get_db)):
    produtos = db.query(Produto).all()
    return produtos


@router.get("/{produto_id}", response_model=ProdutoResponse)
def buscar_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto

@router.put("/{produto_id}", response_model=ProdutoResponse)
def atualizar_produto(
        produto_id: int,
        dados: ProdutoUpdate,
        db: Session = Depends(get_db)
    ):
    produto = db.query(Produto).filter(Produto.id == produto_id).first()

    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(produto, campo, valor)

    db.commit()
    db.refresh(produto)

    return produto