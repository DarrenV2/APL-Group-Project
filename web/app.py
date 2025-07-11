from flask import Flask, render_template, request
from lexer import lexer
from parser import parser
from interpreter import Interpreter
from json import dumps as toJSON

app = Flask(__name__)

@app.route("/")
def main():
    return render_template("site/index.html")

@app.post("/upload-code")
def uploadCode():
    return request.files['inputFile'].read()

@app.post("/run-code")
def runCode():
    code = request.form['code']
    tokens = tokenize(code)

    lexer.input(code)
    parseTree = parser.parse(code, lexer=lexer)

    interpreter = Interpreter(parseTree)
    output = interpreter.interpret()

    return {
        "success": True,
        "response": {
            "tokens": tokens,
            "parseTree": toJSON(parseTree, indent=2),
            "output": output
        },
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