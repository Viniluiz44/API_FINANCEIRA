from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# 1. Adicione esta rota para a raiz "/"
@app.get("/")
async def raiz():
    return {
        "status": "online",
        "mensagem": "API de Controle Financeiro rodando com sucesso!"
    }

# Modelo de dados para a transação
class Transacao(BaseModel):
    valor: float
    categoria: str
    descricao: str
    tipo: str

@app.post("/api/transacao")
async def registrar_transacao(transacao: Transacao):
    try:
        print(f"Transação recebida: {transacao.dict()} em {datetime.now()}")
        return {"status": "sucesso", "mensagem": "Transação registrada!"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)