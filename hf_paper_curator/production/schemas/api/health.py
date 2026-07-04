from typing import Dict, Optional

from pydantic import BaseModel, Field


class ServiceStatus(BaseModel):
    status: str = Field(..., description="Service status", examples=["healthy"])
    message: Optional[str] = Field(None, description="Status detail")


class HealthResponse(BaseModel):
    status: str = Field(..., description="Overall health status", examples=["ok"])
    version: str = Field(..., description="Application version", examples=["0.1.0"])
    environment: str = Field(..., description="Deployment environment", examples=["development"])
    service_name: str = Field(..., description="Service name", examples=["hf-paper-curator-api"])
    services: Optional[Dict[str, ServiceStatus]] = Field(None, description="Individual service statuses")
