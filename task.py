## Importing libraries and files
from agents import financial_analyst, verifier
from tools import FinancialDocumentTool

## Creating simplified task classes until CrewAI is properly installed
class FinancialAnalysisTask:
    def __init__(self):
        self.description = """Conduct a comprehensive analysis of the financial document to address the user's query.
        
        Your analysis should include:
        1. Extract and analyze key financial metrics from the document
        2. Identify trends, patterns, and significant changes in financial performance
        3. Evaluate the company's financial health and position
        4. Assess market opportunities and competitive landscape
        5. Provide specific, actionable insights based on the data
        6. Address the user's specific query with detailed supporting evidence
        """
        
        self.expected_output = """A comprehensive financial analysis report containing:
        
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
        """
        
        self.agent = financial_analyst
        self.tools = [FinancialDocumentTool()]
        self.async_execution = False
    
    def execute(self, inputs: dict) -> str:
        """Execute the financial analysis task"""
        query = inputs.get('query', 'Provide a comprehensive financial analysis')
        file_path = inputs.get('file_path', 'data/TSLA-Q2-2025-Update.pdf')
        
        return self.agent.analyze(query, file_path)

class InvestmentAnalysisTask:
    def __init__(self):
        self.description = """Provide professional investment analysis and recommendations based on the financial document data."""
        self.expected_output = "Professional investment analysis with clear recommendations"
        self.agent = financial_analyst
        self.async_execution = False

class RiskAssessmentTask:
    def __init__(self):
        self.description = """Conduct comprehensive risk assessment based on the financial document data."""
        self.expected_output = "Comprehensive risk assessment report"
        self.agent = financial_analyst
        self.async_execution = False

class DocumentVerificationTask:
    def __init__(self):
        self.description = """Verify the financial document's authenticity, completeness, and data quality."""
        self.expected_output = "Document verification report"
        self.agent = verifier
        self.async_execution = False

# Create task instances
analyze_financial_document = FinancialAnalysisTask()
investment_analysis = InvestmentAnalysisTask()
risk_assessment = RiskAssessmentTask()
verification = DocumentVerificationTask()