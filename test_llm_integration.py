#!/usr/bin/env python3
"""
Test script for LLM integration
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_llm_integration():
    """Test the LLM integration with a simple example"""
    
    # Check if API key is available
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ GEMINI_API_KEY not found in environment variables")
        print("Please make sure you have a .env file with your Gemini API key")
        return False
    
    try:
        from llm_integration import LLMExplainer
        
        # Create explainer instance
        explainer = LLMExplainer()
        print("✅ LLMExplainer initialized successfully")
        
        # Test with a simple code example
        test_code = """
make x = 10
log(x * 2)

if (x > 5) then
begin
  log("X is large!")
end
"""
        
        # Mock tokens and parse tree for testing
        test_tokens = "MAKE(x) EQUALS(=) INTEGER_LITERAL(10) LOG(log) LPAREN(() IDENTIFIER(x) TIMES(*) INTEGER_LITERAL(2) RPAREN())"
        test_parse_tree = '{"program": [{"declaration": ["x", {"number": 10}]}, {"log": {"binop": ["*", {"id": "x"}, {"number": 2}]}}]}'
        test_output = "20\nX is large!"
        
        print("🔄 Generating AI explanation...")
        explanation = explainer.explain_execution(test_code, test_tokens, test_parse_tree, test_output)
        
        if explanation and not explanation.startswith("Error"):
            print("✅ AI explanation generated successfully")
            print("\n--- AI Explanation Preview ---")
            print(explanation[:500] + "..." if len(explanation) > 500 else explanation)
            return True
        else:
            print("❌ Failed to generate AI explanation")
            print(f"Error: {explanation}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing LLM integration: {e}")
        return False

if __name__ == "__main__":
    print("Testing LLM Integration...")
    success = test_llm_integration()
    
    if success:
        print("\n🎉 LLM integration test passed!")
        print("You can now run the web application with AI explanations.")
    else:
        print("\n💥 LLM integration test failed!")
        print("Please check your API key and try again.")
        sys.exit(1) 