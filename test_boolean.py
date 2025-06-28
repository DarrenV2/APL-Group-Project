from lexer import lexer

test_code = """
make x = true
make y = false
log(x)
log(y)
"""

lexer.input(test_code)
for tok in lexer:
    print(f"{tok.type:<18} {tok.value!r:<15}  (line {tok.lineno})") 