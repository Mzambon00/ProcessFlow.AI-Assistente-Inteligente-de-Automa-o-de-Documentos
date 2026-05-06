from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os
from datetime import datetime

app = FastAPI(title="ProcessFlow.AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads/temp"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"message": "ProcessFlow.AI API is running", "status": "active"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "status": "received",
        "message": "Documento recebido com sucesso"
    }

@app.get("/documents")
async def get_documents():
    return {"documents": [], "total": 0}

@app.get("/stats")
async def get_stats():
    return {
        "total_documents": 0,
        "document_types": 0,
        "status": "operational"
    }