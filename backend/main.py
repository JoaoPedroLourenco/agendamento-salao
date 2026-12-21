from fastapi import FastAPI
from app.routes.usuario_route import router as usuario_router
from app.routes.agendamento_route import router as agendamento_router


app = FastAPI(title="API controle de salão de beleza",
    version="1.0.0",
    contact={
        "name": "João Pedro",
        "email": "joaopedrolourencocontato@gmail.com"
    })

app.include_router(usuario_router)
app.include_router(agendamento_router)