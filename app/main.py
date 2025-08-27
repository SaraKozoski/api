from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

valid_tokens = {"valid_token_123"}
destination_api_url = "https://example.com/api/data"


class Payload(BaseModel):
    value: float
    token: str


@app.post("/process")
async def process_payload(payload: Payload):

    if payload.tokrn not in valid_tokens:
        raise HTTPException(status_code=401, detail="Invalid token")

    data_to_send = {"value": payload.value}

    try:
        async with httpx.AsyncClient() as client:
            responde = await client.post(destination_api_url, json=data_to_send)

        return {"status": "success", "resposta_da_outra_api": responde.json() 
                }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"erro ao enviar dados: {str(e)}")