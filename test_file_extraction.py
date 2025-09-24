#!/usr/bin/env python3
"""
Test script for file extraction in AI Summary feature
"""

import frappe
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_file_extraction():
    """Test file extraction for AI summary"""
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
            return False
            
        file_name = wdp_files[0].name
        print(f"Testing file extraction for: {wdp_files[0].title}")
        
        # Test the AI summary API
        result = frappe.call("wdp.api.ai_summary.get_ai_summary", file_name)
        
        if result.get("success"):
            print(f"✅ Success! Extracted {result.get('original_text_length', 0)} characters")
            print(f"Summary: {result.get('summary', 'No summary')[:200]}...")
            return True
        else:
            print(f"❌ Failed: {result.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def test_ocr_file_detection():
    """Test if OCR file detection works"""
    try:
        # Get all files ending with _ocr.docx
        wdp_files = frappe.get_all(
            "WDP File",
            filters={
                "title": ["like", "%_ocr.docx"],
                "is_active": 1
            },
            fields=["name", "title"],
            limit=5
        )
        
        print(f"Found {len(wdp_files)} OCR files:")
        for file in wdp_files:
            print(f"  - {file.title} (ID: {file.name})")
            
        return len(wdp_files) > 0
        
    except Exception as e:
        print(f"❌ Error checking OCR files: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔍 File Extraction Test for AI Summary")
    print("=" * 40)
    
    # Test 1: Check for OCR files
    print("\n1. Checking for OCR files...")
    ocr_files_exist = test_ocr_file_detection()
    
    if ocr_files_exist:
        # Test 2: Test file extraction
        print("\n2. Testing file extraction...")
        extraction_ok = test_file_extraction()
        
        if extraction_ok:
            print("\n✅ All tests passed! File extraction is working correctly.")
        else:
            print("\n❌ File extraction failed. Check the logs for details.")
    else:
        print("\n❌ No OCR files found. Please:")
        print("1. Upload a document (PDF, image, etc.)")
        print("2. Use the OCR feature to create a _ocr.docx file")
        print("3. Run this test again") 