import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LLMExplainer:
    def __init__(self):
        # Configure Gemini API
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Load language documentation
        with open('web/prompt.md', 'r', encoding='utf-8') as f:
            self.language_docs = f.read()
    
    def explain_execution(self, code, tokens, parse_tree, output):
        """
        Generate an explanation of the code execution steps using Gemini
        """
        prompt = f"""
You are an expert programming language interpreter. You will explain the execution steps of a custom programming language called "myLang".

## Language Documentation:
{self.language_docs}

## Code to Analyze:
```
{code}
```

## Execution Information:
- **Tokens Generated:** {tokens}
- **Parse Tree:** {parse_tree}
- **Output:** {output}

Please provide a detailed explanation of how this code is executed step by step, covering:

1. **Lexical Analysis (Tokenization):** Explain what tokens are generated and why
2. **Parsing:** Explain how the parse tree is constructed and what it represents
3. **Interpretation:** Explain how the interpreter executes the code step by step
4. **Output Generation:** Explain what output is produced and why

Make your explanation educational and clear, suitable for someone learning about programming language implementation. Focus on the key concepts and how each phase contributes to the final result.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating explanation: {str(e)}"
    
    def explain_syntax_error(self, code, error_message):
        """
        Generate an explanation when there's a syntax error
        """
        prompt = f"""
You are an expert programming language interpreter. You will help debug a syntax error in a custom programming language called "myLang".

## Language Documentation:
{self.language_docs}

## Code with Error:
```
{code}
```

## Error Message:
{error_message}

Please provide a helpful explanation of:
1. What the syntax error is
2. Why it occurred
3. How to fix it
4. Any relevant language rules that were violated

Make your explanation educational and provide specific guidance on how to correct the error.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating explanation: {str(e)}"

