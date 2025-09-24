# AI Summary Feature Setup

This document explains how to set up the AI Summary feature for OCR-generated files in the WDP system.

## Overview

The AI Summary feature automatically generates summaries for files that have been processed through the OCR (Optical Character Recognition) feature. These files are identified by their filename ending with `_ocr.docx`.

## Features

- **Automatic Detection**: Only shows the summary icon for OCR-generated files
- **AI-Powered Summaries**: Uses external AI API for intelligent text summarization
- **Fallback Summary**: Provides simple text truncation when AI API is unavailable
- **User-Friendly Interface**: Clean, modern UI with loading states and error handling

## Configuration

### 1. Local AI Model Setup (Recommended)

To enable AI-powered summaries, set up a local AI model using Ollama:

#### Install Ollama

```bash
# Install Ollama (https://ollama.ai)
curl -fsSL https://ollama.ai/install.sh | sh

# Pull a model (e.g., phi4-mini)
ollama pull phi4-mini:latest
```

#### Configure in Site Settings

Add the following to your site configuration:

```json
{
  "ai_summary_api_url": "http://localhost:11434/api/generate",
  "ai_summary_model": "phi4-mini:latest"
}
```

#### Test Your Setup

```bash
# Test the API
curl -s -X POST http://localhost:11434/api/generate \
  -d '{ "model": "phi4-mini:latest", "prompt": "Summarize this: Hello world", "stream": false }' \
  | jq -r '.response'
```

#### Alternative: External AI API

If you prefer to use an external AI service, configure:

```json
{
  "ai_summary_api_url": "https://your-ai-api-endpoint.com/summarize",
  "ai_summary_api_key": "your-api-key-here"
}
```

### 2. Fallback Mode

If no AI API is configured, the system will automatically use a simple text truncation method that:

- Takes the first 200 characters of the document
- Tries to end at a complete sentence
- Adds an ellipsis if needed
- Shows a note that AI API should be configured for enhanced summaries

## Usage

### For Users

1. **Upload a document** (PDF, image, etc.)
2. **Use the OCR feature** to extract text and create a `_ocr.docx` file
3. **View the OCR file** - you'll see a new "📄 Summary" icon in the right sidebar
4. **Click the Summary icon** to generate an AI summary
5. **View the summary** in a clean, formatted panel

### For Developers

#### Backend API Endpoints

- `wdp.api.ai_summary.get_ai_summary(entity_name)` - Generate AI summary
- `wdp.api.ai_summary.is_ocr_generated_file(entity_name)` - Check if file is OCR-generated

#### Frontend Components

- `InfoSidebar.vue` - Contains the summary icon and display logic
- The summary icon only appears for files ending with `_ocr.docx`

## File Structure

```
apps/wdp/
├── wdp/api/
│   └── ai_summary.py          # Backend AI summary API
├── frontend/src/components/
│   └── InfoSidebar.vue        # Frontend summary UI
└── AI_SUMMARY_SETUP.md        # This documentation
```

## Error Handling

The system includes comprehensive error handling:

- **API Errors**: Falls back to simple summary if AI API fails
- **File Errors**: Shows appropriate error messages for invalid files
- **Network Errors**: Graceful degradation with user-friendly messages
- **Loading States**: Visual feedback during summary generation

## Security

- All API calls are made server-side to protect API keys
- File content is processed securely with proper cleanup
- User permissions are respected (only file owners can generate summaries)

## Troubleshooting

### Common Issues

1. **Summary icon not appearing**

   - Ensure the file ends with `_ocr.docx`
   - Check that the file was created through the OCR process

2. **Local AI model not working**

   - Verify Ollama is running: `ollama serve`
   - Check model is installed: `ollama list`
   - Test API directly: `curl -X POST http://localhost:11434/api/generate -d '{"model": "phi4-mini:latest", "prompt": "test", "stream": false}'`
   - Run the test script: `python test_ai_integration.py`

3. **Simple summary showing**

   - This is expected when AI API is not configured
   - Configure local AI model or external AI API for enhanced summaries

4. **Connection timeout**
   - Check if Ollama service is running on port 11434
   - Verify firewall settings allow local connections
   - Try different model if current one is slow

### Debug Information

Check the logs for detailed error information:

- Backend errors: `frappe.log_error()` calls
- Frontend errors: Browser console
- API responses: Network tab in browser dev tools

## Future Enhancements

Potential improvements for the AI Summary feature:

- **Caching**: Store summaries to avoid re-generation
- **Multiple Languages**: Support for different document languages
- **Custom Models**: Allow users to choose different AI models
- **Summary Types**: Different summary styles (brief, detailed, bullet points)
- **Export**: Allow downloading summaries as separate files
