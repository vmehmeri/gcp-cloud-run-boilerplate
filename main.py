from fastapi import FastAPI
import uvicorn
import os

app = FastAPI(title="Hello World API", version="1.0.0")

@app.get("/")
async def read_root():
    return {"message": "Hello World from FastAPI on Cloud Run!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)