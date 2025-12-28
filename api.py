"""
FastAPI Web Service for Compliance Auditing
"""
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
import json
import uvicorn
from analyzer import PolicyAnalyzer

app = FastAPI(
    title="Compliance Auditor API",
    description="Professional compliance auditor for SOC2, GDPR, and HIPAA policy analysis",
    version="1.0.0"
)

# Enable CORS for web frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PolicyAnalysisRequest(BaseModel):
    """Request model for policy analysis"""
    policy_text: str = Field(..., description="Company policy text to analyze")
    framework: str = Field(..., description="Compliance framework: SOC2, GDPR, or HIPAA")

class PolicyAnalysisResponse(BaseModel):
    """Response model for policy analysis"""
    framework: str
    risk_score: int = Field(ge=0, le=100)
    risk_level: str
    missing_controls: list[str]
    critical_gaps: list[Dict[str, str]]
    recommendations: list[str]
    audit_readiness: str

# Initialize analyzer
analyzer = PolicyAnalyzer()

@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "service": "Compliance Auditor API",
        "version": "1.0.0",
        "frameworks": ["SOC2", "GDPR", "HIPAA"],
        "endpoints": {
            "analyze": "/analyze - POST policy analysis",
            "analyze_file": "/analyze-file - POST file upload analysis",
            "health": "/health - GET service health",
            "frameworks": "/frameworks - GET supported frameworks"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "compliance-auditor"}

@app.get("/frameworks")
async def get_frameworks():
    """Get supported compliance frameworks"""
    return {
        "frameworks": {
            "SOC2": "SOC 2 Type II Trust Services Criteria",
            "GDPR": "General Data Protection Regulation",
            "HIPAA": "Health Insurance Portability and Accountability Act"
        }
    }

@app.post("/analyze", response_model=PolicyAnalysisResponse)
async def analyze_policy(request: PolicyAnalysisRequest) -> Dict[str, Any]:
    """
    Analyze company policy against specified compliance framework
    
    Returns structured JSON with compliance gaps and recommendations
    """
    try:
        # Validate framework
        if request.framework.upper() not in ["SOC2", "GDPR", "HIPAA"]:
            raise HTTPException(
                status_code=400, 
                detail="Framework must be SOC2, GDPR, or HIPAA"
            )
        
        # Validate policy text
        if not request.policy_text or not request.policy_text.strip():
            raise HTTPException(
                status_code=400, 
                detail="Policy text cannot be empty"
            )
        
        # Perform analysis
        result = analyzer.analyze_policy(request.policy_text, request.framework)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")

@app.post("/analyze-file")
async def analyze_policy_file(
    framework: str,
    file: UploadFile = File(...)
) -> Dict[str, Any]:
    """
    Analyze policy from uploaded file
    
    Supports text files (.txt, .md) and basic document formats
    """
    try:
        # Validate framework
        if framework.upper() not in ["SOC2", "GDPR", "HIPAA"]:
            raise HTTPException(
                status_code=400, 
                detail="Framework must be SOC2, GDPR, or HIPAA"
            )
        
        # Read file content
        try:
            content = await file.read()
            
            # Try to decode as text
            if file.filename.endswith(('.txt', '.md', '.rst')):
                policy_text = content.decode('utf-8')
            else:
                # For other formats, try basic text extraction
                policy_text = content.decode('utf-8', errors='ignore')
                
        except Exception as e:
            raise HTTPException(
                status_code=400, 
                detail=f"Could not read file: {str(e)}"
            )
        
        if not policy_text.strip():
            raise HTTPException(
                status_code=400, 
                detail="File appears to be empty or unreadable"
            )
        
        # Perform analysis
        result = analyzer.analyze_policy(policy_text, framework)
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File analysis error: {str(e)}")

@app.get("/analyze/sample/{framework}")
async def get_sample_analysis(framework: str):
    """
    Get sample analysis for demonstration purposes
    """
    if framework.upper() not in ["SOC2", "GDPR", "HIPAA"]:
        raise HTTPException(
            status_code=400, 
            detail="Framework must be SOC2, GDPR, or HIPAA"
        )
    
    # Sample policy text for demonstration
    sample_policies = {
        "SOC2": """
        Information Security Policy
        
        Our company maintains access controls through user authentication.
        We use firewalls to protect our network perimeter.
        Employee workstations require passwords for access.
        We back up our data regularly to prevent loss.
        """,
        "GDPR": """
        Privacy Policy
        
        We collect personal data from customers for business purposes.
        Customer data is stored securely in our database systems.
        We use customer information to provide our services.
        Data is retained as long as necessary for business operations.
        """,
        "HIPAA": """
        Healthcare Information Security Policy
        
        Access to patient records requires user authentication.
        We train staff on patient privacy requirements.
        Medical records are stored in secure systems.
        We monitor access to protected health information.
        """
    }
    
    sample_text = sample_policies.get(framework.upper(), "")
    result = analyzer.analyze_policy(sample_text, framework)
    
    return {
        "sample_policy": sample_text,
        "analysis": result
    }

if __name__ == "__main__":
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )