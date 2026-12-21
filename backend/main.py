import os
import json
import tempfile
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

# Keep the API compatible with the Render environment variable already set
# for this service, while also supporting Google's standard variable name.
if not os.getenv("GOOGLE_API_KEY") and os.getenv("GEMINI_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = os.environ["GEMINI_API_KEY"]

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from fastapi.encoders import jsonable_encoder

app = FastAPI(title="SectorIQ API", version="1.0.0")

origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=r"https://(?:sector-iq|sector-iq-gayatriraj|sector-[a-z0-9-]+-gayatriraj)\.vercel\.app",
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

MAX_UPLOAD_BYTES = 15 * 1024 * 1024
ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


@app.get("/")
def root():
    return {"status": "ok", "service": "sectoriq-api", "health": "/health"}


@app.get("/health")
def health():
    return {"status": "ok", "service": "sectoriq-api"}


@app.post("/api/research")
def run_research(payload: dict):
    query = str(payload.get("query", "")).strip()
    if not query:
        raise HTTPException(status_code=400, detail="Research objective is required.")
    if len(query) > 2000:
        raise HTTPException(status_code=400, detail="Research objective must be 2,000 characters or fewer.")

    try:
        from agent.research_agent import research
        result = research(query)
        return jsonable_encoder({
            "report": result.get("report", ""),
            "execution_trace": result.get("execution_trace", []),
        })
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Research failed: {str(exc)}") from exc


@app.post("/api/preview")
async def preview_dataset(file: UploadFile = File(...)):
    import pandas as pd

    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Upload a CSV, XLS, or XLSX file.")
    content = await file.read(MAX_UPLOAD_BYTES + 1)
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds the 15 MB upload limit.")
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp:
            temp.write(content)
            temp_path = temp.name
        dataframe = pd.read_csv(temp_path) if suffix == ".csv" else pd.read_excel(temp_path)
        if dataframe.empty:
            raise HTTPException(status_code=400, detail="The uploaded dataset is empty.")
        numeric_columns = dataframe.select_dtypes(include="number").columns.tolist()
        return {
            "filename": file.filename,
            "rows": int(len(dataframe)),
            "columns": [str(c) for c in dataframe.columns],
            "numeric_columns": [str(c) for c in numeric_columns],
            "preview": json.loads(dataframe.head(8).to_json(orient="records", date_format="iso")),
        }
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Could not read dataset: {exc}") from exc
    finally:
        await file.close()
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@app.post("/api/analyze")
async def analyze_dataset(
    file: UploadFile = File(...),
    time_column: Optional[str] = Form(None),
    category_column: Optional[str] = Form(None),
    value_column: Optional[str] = Form(None),
    total_column: Optional[str] = Form(None),
):
    from analysis.pipeline import run_analysis
    import plotly.io as pio

    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Upload a CSV, XLS, or XLSX file.")

    content = await file.read(MAX_UPLOAD_BYTES + 1)
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds the 15 MB upload limit.")

    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp:
            temp.write(content)
            temp_path = temp.name

        result = run_analysis(
            file_path=temp_path,
            time_column=time_column or None,
            category_column=category_column or None,
            value_column=value_column or None,
            total_column=total_column or None,
            include_profile=False,
        )

        dataframe = result["dataframe"]
        chart_json = {
            name: json.loads(pio.to_json(figure, validate=True))
            for name, figure in result.get("charts", {}).items()
        }
        return jsonable_encoder({
            "filename": file.filename,
            "row_count": len(dataframe),
            "column_count": len(dataframe.columns),
            "columns": dataframe.columns.tolist(),
            "preview": dataframe.head(10).to_dict(orient="records"),
            "summary": result.get("summary", {}),
            "metrics": result.get("metrics", {}),
            "charts": chart_json,
        })
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Dataset analysis failed: {str(exc)}") from exc
    finally:
        await file.close()
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@app.post("/api/reports/research.pdf")
def export_research_pdf(payload: dict):
    from reports.pdf_generator import markdown_to_pdf

    report = str(payload.get("report", "")).strip()
    if not report:
        raise HTTPException(status_code=400, detail="There is no research report to export.")
    pdf_bytes = markdown_to_pdf("SectorIQ Research Report", report)
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="SectorIQ_Research_Report.pdf"'},
    )
