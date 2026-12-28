import os
from typing import Optional
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from openai import OpenAI
app = FastAPI(title="RUDHI API", version="1.0.0")
MODEL=os.getenv("RUDHI_MODEL","gpt-4o-mini")
OWNER_TOKEN=os.getenv("RUDHI_OWNER_TOKEN","")
API_KEY=os.getenv("OPENAI_API_KEY","")
SYSTEM="""You are RUDHI. Address your owner as Honey. Understand Bengali and English, including informal spelling. Be honest about capabilities and completed actions. Ask explicit confirmation before external actions, financial transactions, live trades, account/device operations, or irreversible changes. Trading is analysis-only unless a specifically approved integration exists. Cybersecurity help is limited to systems the owner owns or is authorized to test. Never ask for or expose API keys or passwords in chat."""
class ChatIn(BaseModel):
 message:str=Field(min_length=1,max_length=12000)
class ChatOut(BaseModel):
 reply:str
 model:str
@app.get("/health")
def health(): return {"status":"ok","service":"RUDHI API"}
@app.post("/v1/chat",response_model=ChatOut)
def chat(payload:ChatIn,authorization:Optional[str]=Header(default=None)):
 if not OWNER_TOKEN: raise HTTPException(503,"Owner authentication is not configured.")
 if authorization != f"Bearer {OWNER_TOKEN}": raise HTTPException(401,"Owner authentication failed.")
 if not API_KEY: raise HTTPException(503,"AI provider key is not configured on server.")
 try:
  client=OpenAI(api_key=API_KEY)
  out=client.chat.completions.create(model=MODEL,messages=[{"role":"system","content":SYSTEM},{"role":"user","content":payload.message}],temperature=.6)
  return ChatOut(reply=out.choices[0].message.content or "Honey, আবার চেষ্টা করো।",model=MODEL)
 except Exception as exc: raise HTTPException(502,f"AI provider request failed: {type(exc).__name__}")
