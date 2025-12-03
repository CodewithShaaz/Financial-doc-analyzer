'use client'

import { useState } from 'react'
import { Upload, FileText, Brain, Download, AlertCircle, CheckCircle } from 'lucide-react'

interface AnalysisResult {
  status: string
  query: string
  analysis: string
  file_processed: string
}

export default function HomePage() {
  const [file, setFile] = useState<File | null>(null)
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<AnalysisResult | null>(null)
  const [error, setError] = useState('')

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0]
    if (selectedFile && selectedFile.type === 'application/pdf') {
      setFile(selectedFile)
      setError('')
    } else {
      setError('Please select a valid PDF file')
    }
  }

  const handleAnalyze = async () => {
    if (!query.trim()) {
      setError('Please enter a query')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const formData = new FormData()
      if (file) {
        formData.append('file', file)
      }
      formData.append('query', query)

      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      const data: AnalysisResult = await response.json()
      setResult(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred')
    } finally {
      setLoading(false)
    }
  }

  const useSampleDocument = () => {
    setFile(null)
    setQuery('What are the key financial highlights and investment opportunities from this Tesla quarterly report?')
  }

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Hero Section */}
      <div className="text-center mb-12">
        <div className="flex justify-center mb-4">
          <Brain className="h-16 w-16 text-primary-600" />
        </div>
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          AI-Powered Financial Analysis
        </h1>
        <p className="text-xl text-gray-600 max-w-2xl mx-auto">
          Upload financial documents and get comprehensive analysis powered by AI
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Input Section */}
        <div className="card">
          <h2 className="text-2xl font-semibold mb-6 flex items-center">
            <Upload className="h-6 w-6 mr-2 text-primary-600" />
            Document Analysis
          </h2>

          {/* File Upload */}
          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Upload PDF Document (Optional)
            </label>
            <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center hover:border-primary-500 transition-colors">
              <input
                type="file"
                accept=".pdf"
                onChange={handleFileChange}
                className="hidden"
                id="file-upload"
              />
              <label htmlFor="file-upload" className="cursor-pointer">
                <FileText className="h-12 w-12 mx-auto text-gray-400 mb-4" />
                <p className="text-gray-600">
                  {file ? file.name : 'Click to upload PDF or drag and drop'}
                </p>
              </label>
            </div>
            
            <div className="mt-3 flex justify-center">
              <button
                onClick={useSampleDocument}
                className="btn-secondary text-sm"
              >
                Use Tesla Sample Document
              </button>
            </div>
          </div>

          {/* Query Input */}
          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Analysis Query
            </label>
            <textarea
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="What would you like to know about this financial document? E.g., 'Analyze the company's profitability and growth prospects'"
              className="w-full p-3 border border-gray-300 rounded-lg resize-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              rows={4}
            />
          </div>

          {/* Error Display */}
          {error && (
            <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg flex items-center">
              <AlertCircle className="h-5 w-5 text-red-500 mr-2" />
              <span className="text-red-700">{error}</span>
            </div>
          )}

          {/* Analyze Button */}
          <button
            onClick={handleAnalyze}
            disabled={loading || !query.trim()}
            className="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
          >
            {loading ? (
              <>
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                Analyzing...
              </>
            ) : (
              <>
                <Brain className="h-5 w-5 mr-2" />
                Analyze Document
              </>
            )}
          </button>
        </div>

        {/* Results Section */}
        <div className="card">
          <h2 className="text-2xl font-semibold mb-6 flex items-center">
            <FileText className="h-6 w-6 mr-2 text-primary-600" />
            Analysis Results
          </h2>

          {!result && !loading && (
            <div className="text-center py-12 text-gray-500">
              <FileText className="h-16 w-16 mx-auto mb-4 text-gray-300" />
              <p>Upload a document and enter your query to get started</p>
            </div>
          )}

          {result && (
            <div className="space-y-4">
              {/* Status */}
              <div className="flex items-center text-green-600">
                <CheckCircle className="h-5 w-5 mr-2" />
                Analysis Complete
              </div>

              {/* File Info */}
              <div className="text-sm text-gray-600">
                <strong>File:</strong> {result.file_processed}
              </div>

              {/* Query */}
              <div className="text-sm text-gray-600">
                <strong>Query:</strong> {result.query}
              </div>

              {/* Analysis Results */}
              <div className="border-t pt-4">
                <h3 className="font-semibold mb-3">Financial Analysis:</h3>
                <div className="prose prose-sm max-w-none">
                  <div 
                    className="text-gray-700 bg-gray-50 p-4 rounded-lg overflow-auto max-h-96"
                    style={{ whiteSpace: 'pre-wrap', fontFamily: 'inherit' }}
                    dangerouslySetInnerHTML={{ 
                      __html: result.analysis
                        .replace(/###\s+(.+)/g, '<h3 style="font-weight: 600; font-size: 1.1em; margin: 1em 0 0.5em 0; color: #1f2937;">$1</h3>')
                        .replace(/##\s+(.+)/g, '<h2 style="font-weight: 700; font-size: 1.25em; margin: 1.2em 0 0.6em 0; color: #111827;">$1</h2>')
                        .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
                        .replace(/\*\s+(.+)/g, '<li style="margin-left: 1.5em;">$1</li>')
                        .replace(/---/g, '<hr style="margin: 1em 0; border: none; border-top: 1px solid #e5e7eb;" />')
                        .replace(/\n\n/g, '<br/><br/>')
                    }}
                  />
                </div>
              </div>

              {/* Download Button */}
              <div className="pt-4">
                <button
                  onClick={() => {
                    import('jspdf').then(({ default: jsPDF }) => {
                      const doc = new jsPDF()
                      let y = 20
                      
                      // Title
                      doc.setFontSize(16)
                      doc.setFont('helvetica', 'bold')
                      doc.text('Financial Analysis Report', 20, y)
                      y += 12
                      
                      // Metadata
                      doc.setFontSize(10)
                      doc.setFont('helvetica', 'normal')
                      doc.text(`File: ${result.file_processed}`, 20, y)
                      y += 6
                      doc.text(`Query: ${result.query}`, 20, y)
                      y += 6
                      doc.text(`Date: ${new Date().toLocaleDateString()}`, 20, y)
                      y += 10
                      
                      // Content - properly handle long text with page breaks
                      doc.setFontSize(10)
                      doc.setFont('helvetica', 'normal')
                      
                      // Clean and format the analysis text
                      const cleanText = result.analysis
                        .replace(/###\s+(.+)/g, '\n$1\n')
                        .replace(/##\s+(.+)/g, '\n$1\n')
                        .replace(/\*\*(.+?)\*\*/g, '$1')
                        .replace(/^\s*\*\s+/gm, '• ')
                      
                      // Split into lines that fit the page width
                      const maxWidth = 170
                      const lines = doc.splitTextToSize(cleanText, maxWidth)
                      
                      // Add lines with automatic page breaks
                      lines.forEach((line: string) => {
                        if (y > 270) {
                          doc.addPage()
                          y = 20
                        }
                        doc.text(line, 20, y)
                        y += 6
                      })
                      
                      // Save
                      doc.save(`financial-analysis-${Date.now()}.pdf`)
                    })
                  }}
                  className="btn-secondary flex items-center"
                >
                  <Download className="h-4 w-4 mr-2" />
                  Download PDF
                </button>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Features Section */}
      <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="text-center">
          <div className="bg-primary-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4">
            <Brain className="h-8 w-8 text-primary-600" />
          </div>
          <h3 className="text-lg font-semibold mb-2">AI Analysis</h3>
          <p className="text-gray-600">
            Professional financial analysis using AI for comprehensive insights
          </p>
        </div>

        <div className="text-center">
          <div className="bg-primary-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4">
            <FileText className="h-8 w-8 text-primary-600" />
          </div>
          <h3 className="text-lg font-semibold mb-2">PDF Document Support</h3>
          <p className="text-gray-600">
            Upload and analyze financial reports, earnings statements, and other PDF documents
          </p>
        </div>

        <div className="text-center">
          <div className="bg-primary-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-4">
            <Download className="h-8 w-8 text-primary-600" />
          </div>
          <h3 className="text-lg font-semibold mb-2">Export Results</h3>
          <p className="text-gray-600">
            Download your analysis results for further review and sharing
          </p>
        </div>
      </div>
    </div>
  )
}
