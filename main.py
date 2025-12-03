from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
from typing import Optional

from agents import financial_analyst
from task import analyze_financial_document

app = FastAPI(
    title="Financial Document Analyzer",
    description="AI-powered financial document analysis system",
    version="1.0.0"
)

# Add CORS middleware to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def run_crew(query: str, file_path: str = "data/TSLA-Q2-2025-Update.pdf"):
    """Execute the financial analysis crew with the given query and file path"""
    try:
        # Validate file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Financial document not found at: {file_path}")
        
        # Execute the analysis task
        result = analyze_financial_document.execute({
            'query': query,
            'file_path': file_path
        })
        
        return result
        
    except Exception as e:
        raise Exception(f"Analysis execution failed: {str(e)}")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Financial Document Analyzer API is running",
        "status": "healthy"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "sample_document_available": os.path.exists("data/TSLA-Q2-2025-Update.pdf")
    }

@app.post("/analyze")
async def analyze_document(
    file: Optional[UploadFile] = File(None),
    query: str = Form(default="Provide a comprehensive financial analysis of this document")
):
    """Analyze financial document - either uploaded file or sample Tesla document"""
    
    try:
        # Validate query
        if not query or query.strip() == "":
            query = "Provide a comprehensive financial analysis of this document"
        
        # Determine file path
        if file is None:
            # Use sample document
            file_path = "data/TSLA-Q2-2025-Update.pdf"
            if not os.path.exists(file_path):
                raise HTTPException(status_code=404, detail="Sample document not found")
            filename = "TSLA-Q2-2025-Update.pdf"
        else:
            # Handle uploaded file
            if not file.filename.lower().endswith('.pdf'):
                raise HTTPException(status_code=400, detail="Only PDF files are supported")
            
            # Save uploaded file temporarily
            os.makedirs("data", exist_ok=True)
            file_path = f"data/temp_{file.filename}"
            
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)
            
            filename = file.filename
        
        # Process the document
        result = run_crew(query=query, file_path=file_path)
        
        # Clean up temporary file if uploaded
        if file is not None and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass
        
        return {
            "status": "success",
            "query": query,
            "analysis": str(result),
            "file_processed": filename
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    print("Starting Financial Document Analyzer API...")
    print("Open your browser to http://localhost:8000/health to test")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)