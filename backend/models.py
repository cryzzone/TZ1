from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class CalculationRequest(BaseModel):
    data: List[Dict[str, Any]] = Field(..., description="Данные для расчета")
    field: str = Field(..., description="Поле для расчетов")


class CalculationResponse(BaseModel):
    success: bool
    results: Optional[Dict[str, float]] = None
    error: Optional[str] = None
