from fastapi import FastAPI
from routes.produtos import router as produtos_router

app = FastAPI(
    title="Gestão de estoque API",
    description="API para gerenciamento de estoque de produtos",
    version="1.0.0",
    
    )

app.include_router(produtos_router)


@app.get("/")
def home():
    return {
        "message": "Bem-vindo à API de Gestão de Estoque!"
            
    } 