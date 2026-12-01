from fastapi import FastAPI

app = FastAPI(
    title="EcoHouses API",
    version="0.1.0",
    description="Evidence Decision Support per Comunita Energetiche Sostenibili",
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Endpoint minimo di verifica dello stato del servizio."""
    return {"status": "ok", "service": "ecohouses-api"}
