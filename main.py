from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, Field
import logging

# 1. Setup
app = FastAPI(title="Secure Cloud API", version="1.0.0")
logging.basicConfig(level=logging.INFO)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 2. Data Schemas (Shows strong typing skills)
class CloudResource(BaseModel):
    resource_id: str = Field(..., example="i-04f123456789")
    region: str = Field(..., example="us-east-1")
    tags: dict = Field(default_factory=dict)

# 3. Secure Dependency (Mock Authentication)
async def get_current_user(token: str = Depends(oauth2_scheme)):
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return {"user": "admin"}

# 4. Endpoints
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2026-04-30"}

@app.post("/validate", status_code=201)
async def validate_resource(
    resource: CloudResource, 
    user: dict = Depends(get_current_user)
):
    """
    Demonstrates secure, validated resource processing.
    The 'Depends' ensures only authorized users can access this.
    """
    logging.info(f"User {user['user']} is validating {resource.resource_id}")
    
    # Logic simulating cloud validation
    return {
        "validated": True,
        "resource_id": resource.resource_id,
        "message": "Resource complies with corporate cloud policy."
    }
