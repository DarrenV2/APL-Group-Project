# import the lex module from ply library
import ply.lex as lex

# ────────────────────────────────
#  RESERVED WORDS (keywords)
# ────────────────────────────────
reserved = {
    # control / structure
    'make':      'MAKE',
    'begin':     'BEGIN',
    'end':       'END',
    'if':        'IF',
    'then':      'THEN',
    'elseif':    'ELSEIF',
    'else':      'ELSE',
    'while':     'WHILE',
    'for':       'FOR',
    'in':        'IN',
    'break':     'BREAK',
    'continue':  'CONTINUE',

    # I/O
    'log':       'LOG',

    # logical
    'and':       'AND',
    'or':        'OR',
    'not':       'NOT',

    # literals
    'true':      'BOOLEAN_LITERAL',
    'false':     'BOOLEAN_LITERAL',
}

# ────────────────────────────────
#   TOKEN LIST 
# ────────────────────────────────
tokens = [
    # identifiers & literals
    'ID', 'INTEGER_LITERAL', 'FLOAT_LITERAL', 'STRING_LITERAL',

    # arithmetic / assignment
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'MOD', 'EXPO',
    'PLUS_EQUAL', 'SUB_EQUAL', 'MUL_EQUAL', 'DIV_EQUAL', 'EQUALS',

    # comparison
    'EQ', 'NEQ', 'GREATER_THAN', 'LESS_THAN',
    'GREATER_EQUAL', 'LESS_EQUAL',

    # punctuation / delimiters
    'LPAREN', 'RPAREN', 'LBRACKET', 'RBRACKET', 'LCURL', 'RCURL',
] + list(reserved.values())            # bring keyword-token names in here

# ────────────────────────────────
#    REGEX TOKEN RULES
# ────────────────────────────────
# compound assignment
t_PLUS_EQUAL      = r'\+='
t_SUB_EQUAL       = r'-='
t_MUL_EQUAL       = r'\*='
t_DIV_EQUAL       = r'/='

# comparison
t_GREATER_EQUAL   = r'>='
t_LESS_EQUAL      = r'<='
t_EQ              = r'=='
t_NEQ             = r'!='
t_GREATER_THAN    = r'>'
t_LESS_THAN       = r'<'

# arithmetic 
t_PLUS            = r'\+'
t_MINUS           = r'-'
t_TIMES           = r'\*'
t_DIVIDE          = r'/'
t_MOD             = r'%'
t_EXPO            = r'\^'
t_EQUALS          = r'='                

# punctuation
t_LPAREN          = r'\('
t_RPAREN          = r'\)'
t_LBRACKET        = r'\['
t_RBRACKET        = r'\]'
t_LCURL           = r'\{'
t_RCURL           = r'\}'

# ────────────────────────────────
#   IGNORE LIST
# ────────────────────────────────
t_ignore = ' \t'

# ────────────────────────────────
#   COMMENT HANDLING (single & multi line)
# ────────────────────────────────
"""
def t_MLCOMMENT(t):
    r'(?s)\#=.*?=#'           
    t.lexer.lineno += t.value.count('\n')
    pass
"""


def t_COMMENT(t):
    r'\#.*'
    pass
# ────────────────────────────────
#   LITERALS & ID RULES
# ────────────────────────────────
def t_FLOAT_LITERAL(t):
    r'\d+\.\d+'
    t.value = float(t.value)
    return t

def t_INTEGER_LITERAL(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_STRING_LITERAL(t):
    r'\"([^\\\n]|(\\.))*?\"'
    t.value = t.value[1:-1]     # strip quotes
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    # keywords / boolean literals
    t.type = reserved.get(t.value.lower(), 'ID')
    return t

# ────────────────────────────────
#   NEWLINES & ERROR
# ────────────────────────────────
def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}")
    t.lexer.skip(1)

# ────────────────────────────────
# 8.  BUILD & TESTing
# ────────────────────────────────
lexer = lex.lex()

if __name__ == "__main__":
    data = '''
make x = 10
BEGIN
    make x = 20   
    log("x is " + x)
END

for i in 0, 10, 1
BEGIN
    if i >= 5 then
        BEGIN
            log("Reached " + i)
        END
END
'''
    lexer.input(data)
    for tok in lexer:
        print(f"{tok.type:<18} {tok.value!r:<15}  (line {tok.lineno})")
