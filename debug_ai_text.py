#!/usr/bin/env python3
"""
Debug script to show what text is being sent to AI for summarization
"""

import frappe
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def debug_ai_text_extraction():
    """Show exactly what text is extracted and sent to AI"""
    try:
        # Get a sample OCR file
        wdp_files = frappe.get_all(
            "WDP File",
            filters={
                "title": ["like", "%_ocr.docx"],
                "is_active": 1
            },
            fields=["name", "title", "path", "team"],
            limit=1
        )
        
        if not wdp_files:
            print("❌ No OCR files found. Please create an OCR file first.")
            return
            
        file_name = wdp_files[0].name
        print(f"🔍 Debugging text extraction for: {wdp_files[0].title}")
        print("=" * 60)
        
        # Get the file entity
        wdp_file = frappe.get_doc("WDP File", file_name)
        
        # Import the extraction function
        from wdp.api.ai_summary import extract_text_from_docx
        
        # Extract text
        extracted_text = extract_text_from_docx(wdp_file)
        
        if extracted_text:
            print(f"✅ Successfully extracted {len(extracted_text)} characters")
            print("\n📄 EXTRACTED TEXT:")
            print("-" * 40)
            print(extracted_text)
            print("-" * 40)
            
            # Show what the AI prompt looks like
            ai_model = frappe.get_site_config().get("ai_summary_model", "phi4-mini:latest")
            prompt = f"""Please provide a concise summary of the following text in 2-3 sentences:

{extracted_text}

Summary:"""
            
            print(f"\n🤖 AI PROMPT (sent to {ai_model}):")
            print("=" * 60)
            print(prompt)
            print("=" * 60)
            
            print(f"\n📊 STATISTICS:")
            print(f"  - Original text length: {len(extracted_text)} characters")
            print(f"  - Prompt length: {len(prompt)} characters")
            print(f"  - Lines in text: {extracted_text.count(chr(10)) + 1}")
            print(f"  - Words in text: {len(extracted_text.split())}")
            
        else:
            print("❌ Failed to extract text from document")
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    print("🔍 AI Text Extraction Debug")
    print("=" * 40)
    debug_ai_text_extraction() 