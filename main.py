from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

app = FastAPI()

transacoes_db = []

@app.on_event("startup")
def startup_event():
    print("\n" + "="*50)
    print("🚀 API INICIADA COM SUCESSO!")
    print("📊 Link do Relatório: https://api-financeira-dm5x.onrender.com/relatorio")
    print("="*50 + "\n")

@app.get("/")
def read_root():
    return {"mensagem": "API Financeira rodando com sucesso!"}

@app.post("/api/transacao")
async def criar_transacao(request: Request):
    try:
        # Lê o texto cru enviado pelo iPhone e imprime nos logs do Render
        corpo_bruto = await request.body()
        print(text := corpo_bruto.decode('utf-8'))
        print(f"📦 CORPO BRUTO RECEBIDO DO IPHONE:\n{text}")
        
        # Tenta converter para JSON
        transacao = await request.json()
        transacao_limpa = {k.lower(): v for k, v in transacao.items()}
        
        transacoes_db.append(transacao_limpa)
        print(f"✅ Transação salva com sucesso: {transacao_limpa}")
        return {"status": "sucesso", "mensagem": "Transação registrada!"}
    
    except Exception as e:
        print(f"❌ ERRO AO PROCESSAR JSON: {e}")
        return {"status": "erro", "detalhe": str(e)}

@app.get("/relatorio", response_class=HTMLResponse)
def ver_relatorio():
    html_content = """
    <html>
        <head>
            <title>Relatório de Transações</title>
            <meta charset="UTF-8">
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background-color: #f9f9f9; }
                h2 { color: #333; }
                table { border-collapse: collapse; width: 100%; margin-top: 20px; background-color: #fff; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
                th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
                th { background-color: #007bff; color: white; }
                tr:nth-child(even) { background-color: #f2f2f2; }
            </style>
        </head>
        <body>
            <h2>Minhas Transações Financeiras</h2>
            <table>
                <tr>
                    <th>Valor</th>
                    <th>Categoria</th>
                    <th>Descrição</th>
                    <th>Tipo</th>
                </tr>
    """
    for t in transacoes_db:
        html_content += f"<tr><td>R$ {t.get('valor')}</td><td>{t.get('categoria')}</td><td>{t.get('descricao')}</td><td>{t.get('tipo')}</td></tr>"
    
    html_content += """
            </table>
        </body>
    </html>
    """
    return html_content