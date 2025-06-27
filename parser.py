import ply.yacc as yacc
from main import tokens


# grammar rules (bnf)








# Build the parser
parser = yacc.yacc()


# testing parser

result = parser.parse("2 + 1")
print(result)  
