
# import the lex module from ply library
import ply.lex as lex

# Define for reserved words

reserved = {
    'if': 'IF',
    'else': 'ELSE',
    'print': 'PRINT'
}

# Token list: reserved words + basic tokens
tokens = [
    'ID', 'NUMBER',
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'EQUALS'
] + list(reserved.values())


# regex token rules
t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_EQUALS  = r'='

# Ignore spaces and tabs
t_ignore  = ' \t'

#Now THE TOKEN RULES : def t_XXXX

# ignore comments
def t_COMMENT(t):
    r'\#.*'
    pass

# Track line numbers
def t_NEWLINE(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
    



# Identifier rule (including reserved words) check if value is in reseved word dictionary if no it is an ID 
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value, 'ID')  # Check for reserved words
    return t


# Number rule with conversion to int
def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t


def t_error(t):
    print(f"Illegal character '{t.value[0]}' at line {t.lineno}")
    t.lexer.skip(1)



# Build the lexer
lexer = lex.lex()


if __name__ == "__main__":
    input_text = """
if x = 3 + 42 * 1 : print(x / 2)
"""

    lexer.input(input_text)

    print("Tokens:")
    for tok in lexer:
        print(f"{tok.type:<10} {tok.value:<10} (Line: {tok.lineno} )")

