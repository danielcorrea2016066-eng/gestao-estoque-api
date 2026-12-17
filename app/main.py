from fastapi import FastAPI

app = FastAPI(
    title="Gestão de estoque API",
    description="API para gerenciamento de estoque de produtos",
    version="1.0.0",
    
    )
@app.get("/")
def home():
    return {
        "message": "Bem-vindo à API de Gestão de Estoque!"
            
    } 
    
