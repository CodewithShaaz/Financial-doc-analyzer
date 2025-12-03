# Financial Document Analyzer
![Demo Video](demo.gif)
## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using advanced AI-powered analysis. Built with FastAPI backend and Next.js frontend.

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- Node.js 16+ and npm
- Google Gemini API Key

### Installation & Setup

#### 1. Backend Setup (Python FastAPI)

**a. Navigate to project root:**
```bash
cd financial-document-analyzer-debug
```

**b. Activate virtual environment:**
```bash
source .venv/Scripts/activate
```

**c. Install Python dependencies:**
```bash
pip install -r requirements.txt
```

**d. Configure environment variables:**
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here
LLM_MODEL=gemini-2.5-flash
LLM_TEMPERATURE=0.1
```

**e. Start the backend server:**
```bash
"./.venv/Scripts/python.exe" main.py
```
The API will be available at `http://localhost:8000`

#### 2. Frontend Setup (Next.js)

**a. Open a new terminal and navigate to frontend:**
```bash
cd frontend
```

**b. Install frontend dependencies:**
```bash
npm install
```

**c. Start the frontend development server:**
```bash
npm run dev
```
The frontend will be available at `http://localhost:3000`

### Usage

1. Open your browser to `http://localhost:3000`
2. Upload a financial PDF document or use the Tesla sample document
3. Enter your analysis query (e.g., "What are the key financial highlights?")
4. Click "Analyze Document" to get AI-powered analysis
5. View results with formatted output
6. Download analysis as PDF with clean formatting

## 🎯 Features

### Core Features
- ✅ **Upload Financial Documents**: Support for PDF format
- ✅ **AI-Powered Analysis**: Uses Google Gemini 2.5 Flash for comprehensive analysis
- ✅ **Sample Document**: Tesla Q2 2025 quarterly report included
- ✅ **Professional Formatting**: Markdown rendering in browser with proper styling
- ✅ **PDF Export**: Download analysis as professionally formatted PDF
- ✅ **RESTful API**: FastAPI backend with CORS support
- ✅ **Modern UI**: Responsive Next.js frontend with Tailwind CSS

### Analysis Capabilities
- Financial performance metrics and trends
- Investment opportunities identification
- Risk assessment and market positioning
- Professional financial recommendations
- Data-driven insights with specific metrics

## 📚 API Documentation

### Endpoints

#### **GET /**
Health check endpoint
- **Response**: Basic API status

#### **GET /health**
Detailed health check
```json
{
  "status": "healthy",
  "sample_document_available": true
}
```

#### **POST /analyze**
Analyze financial documents
- **Parameters**:
  - `file` (optional): PDF file to upload
  - `query` (required): Analysis question
- **Response**:
```json
{
  "status": "success",
  "query": "Your analysis question",
  "analysis": "Detailed financial analysis report",
  "file_processed": "filename.pdf"
}
```

### Example API Calls

**Using Sample Document:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "query=What are the key financial highlights?"
```

**Upload Custom Document:**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@document.pdf" \
  -F "query=Analyze investment potential"
```

## 🏗️ Architecture

### Backend (FastAPI)
- **main.py**: FastAPI application with CORS middleware
- **agents.py**: Gemini API wrapper and financial analyst agent
- **tools.py**: PDF document processing tools
- **task.py**: Analysis task definitions

### Frontend (Next.js)
- **app/page.tsx**: Main application page with document upload and analysis
- **app/globals.css**: Tailwind CSS styling
- **package.json**: Frontend dependencies including jsPDF for PDF export

### Key Technologies
- **Backend**: FastAPI, Python 3.8+, Google Gemini API
- **Frontend**: Next.js 14, React 18, TypeScript, Tailwind CSS
- **PDF Processing**: PyPDF2 (backend), jsPDF (frontend export)
- **AI Model**: Google Gemini 2.5 Flash via REST API

## 🔧 Configuration

### Environment Variables
- `GOOGLE_API_KEY`: Your Google Gemini API key (required)
- `SERPER_API_KEY`: Optional for web search functionality
- `LLM_MODEL`: Model name (default: gemini-2.5-flash)
- `LLM_TEMPERATURE`: Model temperature (default: 0.1)

### Model Configuration
The system uses Google Gemini API v1 endpoint with configurable model via environment variables. No hardcoded model names - all configuration is centralized in `.env`.

## 🐛 Troubleshooting

### Common Issues

**Backend won't start:**
- Ensure virtual environment is activated
- Use full path: `"./.venv/Scripts/python.exe" main.py`
- Check if port 8000 is available

**Frontend errors:**
- Run `npm install` in frontend directory
- Ensure backend is running on port 8000
- Check browser console for CORS errors

**API errors:**
- Verify `GOOGLE_API_KEY` in `.env` file
- Ensure model name is `gemini-2.5-flash`
- Check API quota and billing in Google Cloud Console

**PDF download issues:**
- Clear browser cache
- Ensure `jspdf` is installed: `npm install jspdf`
- Check browser console for JavaScript errors

## 📋 Testing

### Backend Testing
```bash
# Health check
curl http://localhost:8000/health

# Test with sample document
curl -X POST "http://localhost:8000/analyze" \
  -F "query=Analyze financial performance"
```

### Frontend Testing
1. Open `http://localhost:3000`
2. Click "Use Tesla Sample Document"
3. Click "Analyze Document"
4. Verify results display with formatting
5. Test "Download PDF" functionality

## 🚀 Deployment Considerations

### Production Recommendations
1. **Environment Variables**: Use proper secrets management
2. **CORS**: Update allowed origins for production domains
3. **Rate Limiting**: Implement API rate limiting
4. **Error Tracking**: Add Sentry or similar error tracking
5. **Logging**: Implement structured logging
6. **Database**: Store analysis results and user sessions
7. **Queue System**: Use Celery/Redis for long-running analyses
8. **Caching**: Implement Redis caching for repeated queries

## 📝 Project Structure
```
financial-document-analyzer-debug/
├── .env                    # Environment configuration
├── main.py                 # FastAPI application
├── agents.py               # AI agents and Gemini API wrapper
├── tools.py                # Document processing tools
├── task.py                 # Analysis tasks
├── requirements.txt        # Python dependencies
├── data/                   # Sample documents
│   └── TSLA-Q2-2025-Update.pdf
└── frontend/               # Next.js frontend
    ├── package.json        # Frontend dependencies
    ├── app/
    │   ├── page.tsx       # Main application page
    │   ├── layout.tsx     # App layout
    │   └── globals.css    # Tailwind styles
    └── public/            # Static assets
```

## 🤝 Contributing

This project is for educational purposes. For improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is for educational purposes.

---

**Built with ❤️ using FastAPI, Next.js, and Google Gemini AI**
