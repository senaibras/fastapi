from fastapi import FastAPI

# Criamos a instância da nossa API (o "restaurante")
app = FastAPI(title="Minha Primeira API de IA e Dados")

# Criamos a primeira rota: a "página inicial" ou raiz (/)
@app.get("/")
def ler_raiz():
    return {"mensagem": "Olá, Mundo! Minha API FastAPI está funcionando perfeitamente."}

# Criamos uma rota dinâmica para receber parâmetros
@app.get("/saudar/{nome}")
def saudar_usuario(nome: str):
    return {
        "mensagem": f"Olá, {nome}!",
        "status": "Pronto para processar dados"
    }