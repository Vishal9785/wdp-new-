# Testing AI Summary Feature

This document provides instructions for testing the AI Summary feature implementation.

## Prerequisites

1. Ensure you have a WDP system running
2. Have at least one OCR-generated file (ending with `_ocr.docx`)
3. Optional: Configure AI API for enhanced summaries

## Test Steps

### 1. Create an OCR File

1. Upload a document (PDF, image, etc.) to your WDP
2. Use the OCR feature to extract text
3. Verify that a new file ending with `_ocr.docx` is created

### 2. Test the Summary Icon

1. Navigate to the OCR-generated file
2. Look for the new "📄 Summary" icon in the right sidebar
3. The icon should only appear for files ending with `_ocr.docx`

### 3. Test Summary Generation

1. Click the Summary icon
2. Verify that a loading spinner appears
3. Check that a summary is generated and displayed
4. Verify the summary shows the original text length

### 4. Test Error Handling

1. Try to access summary for non-OCR files (should not show icon)
2. Test with corrupted files (should show error message)
3. Test network failures (should fall back to simple summary)

## Backend API Testing

### Test the API endpoints directly:

```python
# Test if file is OCR-generated
import frappe
result = frappe.call("wdp.api.ai_summary.is_ocr_generated_file", "your-file-name")
print(result)

# Test summary generation
result = frappe.call("wdp.api.ai_summary.get_ai_summary", "your-file-name")
print(result)
```

## Frontend Testing

### Check Vue component:

1. Open browser dev tools
2. Navigate to an OCR file
3. Check console for any JavaScript errors
4. Verify the summary tab appears in the sidebar

## Expected Behavior

### For OCR Files:

- ✅ Summary icon appears in right sidebar
- ✅ Clicking icon generates summary
- ✅ Summary displays in formatted panel
- ✅ Loading states work correctly
- ✅ Error handling shows user-friendly messages

### For Non-OCR Files:

- ❌ Summary icon does not appear
- ❌ No summary functionality available

### For Errors:

- ✅ Graceful error handling
- ✅ User-friendly error messages
- ✅ Fallback to simple summary when AI API fails

## Configuration Testing

### Test AI API Configuration:

1. **Without AI API configured:**

   - Should show simple summary
   - Should include note about configuring AI API

2. **With AI API configured:**
   - Should call external API
   - Should return AI-generated summary
   - Should handle API errors gracefully

## Performance Testing

1. **Large files:** Test with documents > 10MB
2. **Many files:** Test with multiple OCR files
3. **Concurrent requests:** Test multiple users generating summaries

## Security Testing

1. **File permissions:** Ensure only file owners can generate summaries
2. **API key security:** Verify API keys are not exposed to frontend
3. **Input validation:** Test with malicious file names/content

## Troubleshooting

### Common Issues:

1. **Icon not appearing:**

   - Check file name ends with `_ocr.docx`
   - Verify file was created through OCR process
   - Check browser console for JavaScript errors

2. **Summary not generating:**

   - Check backend logs for Python errors
   - Verify file content is accessible
   - Test API connectivity

3. **AI API not working:**
   - Verify API URL and key in site config
   - Check network connectivity
   - Review API endpoint format

### Debug Commands:

```bash
# Check backend logs
tail -f logs/web.log

# Check frontend console
# Open browser dev tools and check console tab

# Test API directly
curl -X POST http://your-site/api/method/wdp.api.ai_summary.get_ai_summary \
  -H "Content-Type: application/json" \
  -d '{"entity_name": "your-file-name"}'
```

## Success Criteria

The implementation is successful if:

1. ✅ Summary icon appears only for OCR files
2. ✅ Summary generation works with/without AI API
3. ✅ Error handling is graceful and user-friendly
4. ✅ UI is clean and modern
5. ✅ Performance is acceptable for typical file sizes
6. ✅ Security is maintained (no API key exposure)
7. ✅ Documentation is complete and accurate
