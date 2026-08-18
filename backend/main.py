from fastapi import FastAPI

app = FastAPI(title="Research Agent API")


@app.get("/")
def root():
    return {"message": "Research Agent API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"} 