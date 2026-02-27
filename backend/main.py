from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import json
import csv
from io import StringIO
from pathlib import Path

from calculator import Calculator, CalculationError
from models import CalculationRequest, CalculationResponse

app = FastAPI(title="Модуль расчета показателей", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

frontend_path = Path(__file__).parent.parent / "frontend"


@app.get("/", response_class=HTMLResponse)
async def root():
    index_file = frontend_path / "index.html"
    return index_file.read_text(encoding="utf-8")


@app.post("/api/calculate", response_model=CalculationResponse)
async def calculate(request: CalculationRequest):
    try:
        calculator = Calculator()
        results = calculator.process_data(request.data, request.field)
        
        return CalculationResponse(
            success=True,
            results=results
        )
    except CalculationError as e:
        return CalculationResponse(
            success=False,
            error=str(e)
        )
    except Exception as e:
        return CalculationResponse(
            success=False,
            error=f"Неожиданная ошибка: {str(e)}"
        )


@app.post("/api/upload", response_model=CalculationResponse)
async def upload_file(file: UploadFile = File(...), field: str = "value"):
    try:
        content = await file.read()
        content_str = content.decode("utf-8")
        
        if file.filename.endswith(".json"):
            data = json.loads(content_str)
        elif file.filename.endswith(".csv"):
            csv_reader = csv.DictReader(StringIO(content_str))
            data = []
            for row in csv_reader:
                converted_row = {}
                for key, value in row.items():
                    try:
                        converted_row[key] = float(value)
                    except ValueError:
                        converted_row[key] = value
                data.append(converted_row)
        else:
            raise HTTPException(
                status_code=400,
                detail="Неподдерживаемый формат файла. Используйте JSON или CSV"
            )
        
        calculator = Calculator()
        results = calculator.process_data(data, field)
        
        return CalculationResponse(
            success=True,
            results=results
        )
        
    except json.JSONDecodeError:
        return CalculationResponse(
            success=False,
            error="Ошибка парсинга JSON файла"
        )
    except CalculationError as e:
        return CalculationResponse(
            success=False,
            error=str(e)
        )
    except Exception as e:
        return CalculationResponse(
            success=False,
            error=f"Ошибка обработки файла: {str(e)}"
        )


@app.get("/api/health")
async def health():
    return {"status": "ok"}


app.mount("/static", StaticFiles(directory=frontend_path), name="static")
