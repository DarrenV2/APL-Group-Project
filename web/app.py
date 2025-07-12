from flask import Flask, render_template, request
from lexer import lexer
from parser import parser
from interpreter import Interpreter
from llm_integration import LLMExplainer
from json import dumps as toJSON

app = Flask(__name__)

# Initialize LLM explainer
try:
    llm_explainer = LLMExplainer()
    llm_available = True
except Exception as e:
    print(f"LLM integration not available: {e}")
    llm_available = False

@app.route("/")
def main():
    return render_template("site/index.html")

@app.post("/upload-code")
def uploadCode():
    return request.files['inputFile'].read()

@app.post("/run-code")
def runCode():
    try:
        code = request.form['code']
        tokens = tokenize(code)

        lexer.input(code)
        parseTree = parser.parse(code, lexer=lexer)

        if parseTree is None:
            error_msg = "Parsing failed - syntax error in code"
            ai_explanation = ""
            if llm_available:
                ai_explanation = llm_explainer.explain_syntax_error(code, error_msg)
            
            return {
                "success": False,
                "error": error_msg,
                "ai_explanation": ai_explanation
            }

        interpreter = Interpreter()
        output = interpreter.interpret(parseTree)

        # Generate AI explanation
        ai_explanation = ""
        if llm_available:
            ai_explanation = llm_explainer.explain_execution(
                code, tokens, toJSON(parseTree, indent=2), output
            )

        return {
            "success": True,
            "response": {
                "tokens": tokens,
                "parseTree": toJSON(parseTree, indent=2),
                "output": output,
                "ai_explanation": ai_explanation
            },
        }
    except Exception as e:
        error_msg = str(e)
        ai_explanation = ""
        if llm_available:
            ai_explanation = llm_explainer.explain_syntax_error(code, error_msg)
        
        return {
            "success": False,
            "error": error_msg,
            "ai_explanation": ai_explanation
        }

def tokenize(code):
    tokens = []
    lexer.input(code)

    lastLine = [1, []]

    for tok in lexer:
        tokenStr = f"{tok.type}({tok.value})"

        if tok.lineno != lastLine[0]:
            tokens.append(" ".join(lastLine[1]))
            lastLine = [tok.lineno, []]

        lastLine[1].append(tokenStr)

    return "\n".join(tokens).strip()

if __name__ == "__main__":
    app.run()