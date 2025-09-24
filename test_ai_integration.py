#!/usr/bin/env python3
"""
Test script for AI Summary integration with local Ollama
"""

import requests
import json

def test_ollama_connection():
    """Test the local Ollama API connection"""
    try:
        url = "http://localhost:11434/api/generate"
        
        payload = {
            "model": "phi4-mini:latest",
            "prompt": "Summarize this text in 2-3 sentences: The quick brown fox jumps over the lazy dog. This is a test document for AI summarization.",
            "stream": False
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        print("Testing Ollama API connection...")
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            summary = result.get("response", "No response")
            print(f"✅ Success! AI Response: {summary}")
            return True
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Connection failed: {str(e)}")
        return False

def test_summarization_prompt():
    """Test the summarization prompt format"""
    sample_text = """
    This is a sample document about artificial intelligence and machine learning. 
    AI has become increasingly important in modern technology, with applications 
    ranging from natural language processing to computer vision. Machine learning 
    algorithms can now process vast amounts of data to identify patterns and make 
    predictions with remarkable accuracy.
    """
    
    prompt = f"""Please provide a concise summary of the following text in 2-3 sentences:

{sample_text}

Summary:"""
    
    print("\nTesting summarization prompt...")
    print(f"Prompt length: {len(prompt)} characters")
    print("Prompt preview:")
    print("-" * 50)
    print(prompt[:200] + "..." if len(prompt) > 200 else prompt)
    print("-" * 50)
    
    return prompt

if __name__ == "__main__":
    print("🤖 AI Summary Integration Test")
    print("=" * 40)
    
    # Test 1: Connection
    connection_ok = test_ollama_connection()
    
    # Test 2: Prompt format
    prompt = test_summarization_prompt()
    
    if connection_ok:
        print("\n✅ All tests passed! Your local AI model is ready for integration.")
        print("\nNext steps:")
        print("1. Configure your site settings with:")
        print("   - ai_summary_api_url: http://localhost:11434/api/generate")
        print("   - ai_summary_model: phi4-mini:latest")
        print("2. Test the WDP AI summary feature with an OCR-generated file")
    else:
        print("\n❌ Tests failed. Please check:")
        print("1. Is Ollama running? (ollama serve)")
        print("2. Is the model installed? (ollama pull phi4-mini:latest)")
        print("3. Is the API accessible? (curl http://localhost:11434/api/generate)") 