from app.rag.ingest import ingest_json

ingest_json(
    "data/json/sample.json",
    "finance"
)

print("Data ingested successfully")