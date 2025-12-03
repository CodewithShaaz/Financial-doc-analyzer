# Financial Document Analyzer - Frontend

A modern Next.js frontend for the Financial Document Analyzer API, powered by advanced AI technology built by Shaaz.

## Features

- 🎨 **Modern UI** - Clean, responsive design with Tailwind CSS
- 📁 **File Upload** - Drag & drop PDF document upload
- 🤖 **AI Analysis** - Real-time financial document analysis
- 📊 **Structured Results** - Professional financial analysis format
- 💾 **Export Results** - Download analysis as text file
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile

## Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first CSS framework
- **Lucide React** - Beautiful icons
- **Axios** - HTTP client for API calls

## Getting Started

### Prerequisites

Make sure your backend API is running on `http://localhost:8000`

### Installation

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the development server:**
   ```bash
   npm run dev
   ```

4. **Open your browser:**
   Visit `http://localhost:3000`

## Usage

1. **Upload PDF** - Click to upload a financial document or use the sample Tesla document
2. **Enter Query** - Ask specific questions about the financial document
3. **Analyze** - Click "Analyze Document" to get advanced AI-powered insights
4. **Review Results** - View comprehensive financial analysis
5. **Download** - Export the analysis results

## Example Queries

- "What are the key financial highlights and growth prospects?"
- "Analyze the company's profitability and cash flow trends"
- "What are the main investment risks and opportunities?"
- "Compare this quarter's performance to previous periods"

## API Integration

The frontend connects to your Python FastAPI backend at `http://localhost:8000/analyze`

## Build for Production

```bash
npm run build
npm start
```

## Features Overview

### Home Page Components

- **File Upload Area** - Drag & drop interface for PDF uploads
- **Query Input** - Text area for analysis questions
- **Results Display** - Formatted analysis results
- **Sample Document** - Quick start with Tesla financial report
- **Export Functionality** - Download analysis as text file

### Responsive Design

- **Desktop** - Two-column layout with upload and results side by side
- **Mobile** - Stacked layout optimized for touch interaction
- **Tablet** - Adaptive layout that works on all screen sizes

## Customization

### Styling
- Edit `app/globals.css` for global styles
- Modify `tailwind.config.js` for theme customization

### API Endpoint
- Update the fetch URL in `app/page.tsx` if your backend runs on a different port

### UI Components
- Icons from `lucide-react` can be easily swapped
- Layout components are modular and reusable
