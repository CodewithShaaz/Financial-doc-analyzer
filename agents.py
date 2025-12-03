## Importing libraries and files
import os
import requests
import json
from dotenv import load_dotenv
load_dotenv()

from tools import search_tool, FinancialDocumentTool

### Creating a simple Gemini API wrapper
class GeminiAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        # Use the model name from environment variable; default to a supported model
        model_name = os.getenv("LLM_MODEL", "gemini-2.5-flash")
        # Use v1 endpoint which supports current Gemini models
        self.base_url = f"https://generativelanguage.googleapis.com/v1/models/{model_name}:generateContent"
    
    def invoke(self, prompt):
        """Make a request to Gemini API"""
        try:
            headers = {
                'Content-Type': 'application/json',
            }
            
            data = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }],
                "generationConfig": {
                    "temperature": float(os.getenv("LLM_TEMPERATURE", "0.1")),
                    "maxOutputTokens": 8192,
                }
            }
            
            response = requests.post(
                f"{self.base_url}?key={self.api_key}",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                
                # Check if candidates exist
                if 'candidates' in result and len(result['candidates']) > 0:
                    candidate = result['candidates'][0]
                    
                    # Check if content exists
                    if 'content' in candidate:
                        content = candidate['content']
                        
                        # Check if parts exist
                        if 'parts' in content and len(content['parts']) > 0:
                            return SimpleResponse(content['parts'][0]['text'])
                        else:
                            return SimpleResponse(f"API response missing 'parts'. Response: {json.dumps(result, indent=2)}")
                    else:
                        return SimpleResponse(f"API response missing 'content'. Response: {json.dumps(result, indent=2)}")
                else:
                    return SimpleResponse(f"No candidates in response. Full response: {json.dumps(result, indent=2)}")
            else:
                return SimpleResponse(f"API Error: {response.status_code} - {response.text}")
                
        except KeyError as e:
            return SimpleResponse(f"Error parsing Gemini API response - missing key: {str(e)}")
        except Exception as e:
            return SimpleResponse(f"Error calling Gemini API: {str(e)}")

class SimpleResponse:
    def __init__(self, content):
        self.content = content

def compare_approaches(document_content, query):
    """Compare direct Gemini vs our structured approach"""
    
    # Direct Gemini approach (simple)
    simple_prompt = f"Analyze this document: {query}\n\nDocument: {document_content[:1000]}..."
    
    # Our structured approach (professional)
    structured_prompt = f"""
    As a Senior Financial Analyst with 15+ years in investment banking and equity research, 
    analyze the following financial document to answer this query: {query}
    
    Document Content:
    {document_content[:3000]}...
    
    Provide a comprehensive analysis including:
    
    ## Executive Summary
    - Key findings and recommendations
    
    ## Financial Performance Analysis
    - Revenue and profitability trends
    - Key financial ratios and metrics
    - Cash flow analysis
    - Balance sheet strength
    
    ## Market Position & Strategy
    - Competitive positioning
    - Growth opportunities
    - Strategic initiatives
    
    ## Investment Perspective
    - Strengths and opportunities
    - Risks and challenges
    - Investment recommendation with rationale
    
    ## Specific Response to User Query
    - Direct answer to the user's question
    - Supporting evidence from the financial document
    
    Base your analysis solely on the document content provided and maintain professional objectivity.
    """
    
    return simple_prompt, structured_prompt

### Loading LLM
llm = None
api_key = os.getenv("GOOGLE_API_KEY")
if api_key and api_key != "your_gemini_api_key_here":
    try:
        llm = GeminiAPI(api_key)
        print("✅ Gemini API wrapper initialized successfully")
    except Exception as e:
        print(f"Warning: Could not initialize Gemini API: {e}")
        llm = None
else:
    print("⚠️  Google API key not configured properly")

# For now, create simplified agent classes until CrewAI is properly installed
class FinancialAnalyst:
    def __init__(self):
        self.role = "Senior Financial Analyst"
        self.goal = "Provide comprehensive and accurate financial analysis"
        self.verbose = True
        self.memory = True
        self.backstory = (
            "You are an experienced financial analyst with 15+ years in investment banking and equity research. "
            "You specialize in analyzing corporate financial statements, market trends, and investment opportunities. "
            "You provide data-driven insights and recommendations based on rigorous financial analysis. "
            "You always support your conclusions with specific financial metrics and market context. "
            "You maintain professional ethics and provide balanced, objective investment advice. "
            "You clearly communicate complex financial concepts and identify both opportunities and risks."
        )
        self.tools = [FinancialDocumentTool()]
        self.llm = llm
        self.max_iter = 3
        self.allow_delegation = False
    
    def analyze(self, query: str, file_path: str = "data/TSLA-Q2-2025-Update.pdf") -> str:
        """Analyze financial document based on query"""
        try:
            # Get document content
            pdf_tool = FinancialDocumentTool()
            document_content = pdf_tool.run(file_path)
            
            if "Error" in document_content:
                return f"Analysis failed: {document_content}"
            
            # Create analysis prompt
            prompt = f"""
            As a Senior Financial Analyst, analyze the following financial document to answer this query: {query}
            
            Document Content (excerpt):
            {document_content[:3000]}...
            
            Provide a comprehensive analysis including:
            1. Key financial metrics and trends
            2. Investment opportunities and risks
            3. Market positioning
            4. Specific answer to the user's query
            
            Base your analysis solely on the document content provided.
            """
            
            if self.llm:
                try:
                    response = self.llm.invoke(prompt)
                    return response.content
                except Exception as e:
                    return f"LLM analysis failed: {str(e)}. Please check your OpenAI API configuration."
            else:
                return "LLM not configured. Please set your OPENAI_API_KEY in the .env file."
                
        except Exception as e:
            return f"Analysis error: {str(e)}"

class DocumentVerifier:
    def __init__(self):
        self.role = "Financial Document Verifier"
        self.goal = "Verify and validate financial documents"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

class InvestmentAdvisor:
    def __init__(self):
        self.role = "Investment Advisor"
        self.goal = "Provide professional investment recommendations"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

class RiskAssessor:
    def __init__(self):
        self.role = "Risk Assessment Expert"
        self.goal = "Conduct comprehensive risk analysis"
        self.tools = [FinancialDocumentTool()]
        self.llm = llm

# Create instances
financial_analyst = FinancialAnalyst()
verifier = DocumentVerifier()
investment_advisor = InvestmentAdvisor()
risk_assessor = RiskAssessor()
