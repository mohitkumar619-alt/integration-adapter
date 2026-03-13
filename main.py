from fastapi import FastAPI


app = FastAPI(title="Integration Adapter Backend")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}

