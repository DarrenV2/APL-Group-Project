import ply.yacc as yacc
import ply.lex as lex

# Get the token list from the lexer (assuming lexer.py is in the same directory)
# Or, copy-paste the token list directly if lexer.py is not available
from lexer import tokens, reserved, lexer  # Import tokens, reserved, and lexer instance from the provided lexer

# Define operator precedence and associativity
# Lower numbers mean lower precedence (evaluated later)
# Same precedence levels are evaluated based on associativity (left or right)
precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('right', 'NOT'),
    ('left', 'EQ', 'NEQ'),
    ('left', 'GREATER_THAN', 'LESS_THAN', 'GREATER_EQUAL', 'LESS_EQUAL'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE', 'MOD'),
    ('right', 'EXPO'),      # Exponentiation is typically right-associative
    ('right', 'UMINUS'),    # Unary minus (e.g., -5)
)

# Define the start symbol of the grammar
start = 'program'

# ----------------------------------------------------------------------
# PROGRAM STRUCTURE
# ----------------------------------------------------------------------

# A program is a sequence of statements
def p_program(p):
    '''program : statement_list'''
    p[0] = ('program', p[1])

def p_statement_list(p):
    '''statement_list : statement
                      | statement statement_list'''
    if len(p) == 2:
        p[0] = [p[1]]
    else:
        p[0] = [p[1]] + p[2]

# ----------------------------------------------------------------------
# STATEMENT RULES
# ----------------------------------------------------------------------

def p_statement(p):
    '''statement : declaration
                 | assignment
                 | compound_assignment
                 | if_statement
                 | log_statement
                 | while_statement
                 | for_statement'''
    p[0] = p[1]

# ----------------------------------------------------------------------
# DECLARATION AND ASSIGNMENT
# ----------------------------------------------------------------------

def p_declaration(p):
    '''declaration : MAKE IDENTIFIER EQUALS expr'''
    p[0] = ('declaration', p[2], p[4])  # ('declaration', 'variable_name', 'expression_value')

def p_assignment(p):
    '''assignment : IDENTIFIER EQUALS expr'''
    p[0] = ('assignment', p[1], p[3])   # ('assignment', 'variable_name', 'expression_value')

def p_compound_assignment(p):
    '''
    compound_assignment : IDENTIFIER PLUS_EQUAL expr
                        | IDENTIFIER SUB_EQUAL expr
                        | IDENTIFIER MUL_EQUAL expr
                        | IDENTIFIER DIV_EQUAL expr
    '''

    p[0] = ('compound_assignment', p[1], p[2], p[3])

# ----------------------------------------------------------------------
# ARITHMETIC EXPRESSIONS
# ----------------------------------------------------------------------

def p_expr_binop(p):
    '''expr : expr PLUS expr
            | expr MINUS expr
            | expr TIMES expr
            | expr DIVIDE expr
            | expr MOD expr
            | expr EXPO expr'''
    p[0] = ('binop', p[2], p[1], p[3])  # ('binop', 'operator', 'left_operand', 'right_operand')

def p_expr_group(p):
    '''expr : LPAREN expr RPAREN'''
    p[0] = p[2]  # The expression inside the parentheses

def p_expr_number(p):
    '''expr : INTEGER_LITERAL
            | FLOAT_LITERAL'''
    p[0] = ('number', p[1])

def p_expr_id(p):
    '''expr : IDENTIFIER'''
    p[0] = ('id', p[1])

def p_expr_uminus(p):
    '''expr : MINUS expr %prec UMINUS'''
    p[0] = ('uminus', p[2])  # Unary minus

# ----------------------------------------------------------------------
# COMPARISON EXPRESSIONS
# ----------------------------------------------------------------------

def p_comp_wrapped(p):
    '''
    comp : LPAREN comp RPAREN
    '''
    p[0] = p[2]

def p_comp_binop(p):
    '''comp : comp GREATER_THAN comp
            | comp GREATER_EQUAL comp
            | comp EQ comp
            | comp LESS_THAN comp
            | comp LESS_EQUAL comp
            | comp NEQ comp'''
    p[0] = ('comparison', p[2], p[1], p[3])  # ('comparison', 'operator', 'left_operand', 'right_operand')

def p_comp_logical(p):
    '''
    comp : NOT comp
         | comp AND comp
         | comp OR comp
    '''

    if len(p[1:]) == 2:
        # not
        p[0] = ('not', p[2])
    else:
        p[0] = ('logical', p[2], p[1], p[3])

def p_comp_expr(p):
    '''comp : expr'''
    p[0] = p[1]  # An expression can also be a comparison (e.g., just a number)

def p_comp_boolean_literal(p):
    '''comp : BOOLEAN_LITERAL'''
    p[0] = ('boolean_literal', p[1])

# ----------------------------------------------------------------------
# LOG STATEMENT
# ----------------------------------------------------------------------

def p_log_statement(p):
    '''log_statement : LOG LPAREN log_value RPAREN'''
    p[0] = ('log', p[3])

def p_log_value(p):
    '''log_value : STRING_LITERAL
                 | INTEGER_LITERAL
                 | FLOAT_LITERAL
                 | IDENTIFIER
                 | BOOLEAN_LITERAL
                 | expr'''
    # For literals, wrap them in a tuple to distinguish from IDENTIFIER or expr
    if p.slice[1].type == 'STRING_LITERAL':
        p[0] = ('string_literal', p[1])
    elif p.slice[1].type == 'INTEGER_LITERAL':
        p[0] = ('integer_literal', p[1])
    elif p.slice[1].type == 'FLOAT_LITERAL':
        p[0] = ('float_literal', p[1])
    elif p.slice[1].type == 'BOOLEAN_LITERAL':
        p[0] = ('boolean_literal', p[1])
    elif p.slice[1].type == 'IDENTIFIER':
        p[0] = ('id', p[1])
    else:  # It's an expr
        p[0] = p[1]

def p_log_string_op(p):
    '''
    log_value : STRING_LITERAL PLUS log_value
              | log_value PLUS STRING_LITERAL
              | expr PLUS STRING_LITERAL
    '''

    p[0] = ('concat', p[1], p[3])

# ----------------------------------------------------------------------
# SELECTION (IF STATEMENT)
# ----------------------------------------------------------------------

def p_if_statement(p):
    '''if_statement : IF LPAREN comp RPAREN THEN block
                    | IF LPAREN comp RPAREN THEN block ELSE block
                    | IF LPAREN comp RPAREN THEN block ELSE if_statement'''
    if len(p) == 7:
        p[0] = ('if', p[3], p[6])  # ('if', 'condition', 'then_block')
    elif len(p) == 9:
        if p[8][0] == 'if':  # Check if it's an ELSEIF (nested if)
            p[0] = ('if_else_if', p[3], p[6], p[8])  # ('if_else_if', 'condition', 'then_block', 'else_if_statement')
        else:
            p[0] = ('if_else', p[3], p[6], p[8])     # ('if_else', 'condition', 'then_block', 'else_block')

# ----------------------------------------------------------------------
# BLOCK
# ----------------------------------------------------------------------

def p_block(p):
    '''block : BEGIN statement_list END
             | BEGIN END'''  # Allow empty blocks
    if len(p) == 4:
        p[0] = ('block', p[2])  # ('block', 'list_of_statements')
    else:
        p[0] = ('block', [])    # Empty block

# ----------------------------------------------------------------------
# LOOPS
# ----------------------------------------------------------------------

def p_for_statement(p):
    '''for_statement : FOR IDENTIFIER IN for_range_value COMMA for_range_value COMMA for_range_value block'''
    p[0] = ('for_loop', p[2], p[4], p[6], p[8], p[9])  # ('for_loop', 'iterator_id', 'start', 'end', 'step', 'block')

def p_for_range_value(p):
    '''for_range_value : IDENTIFIER
                       | INTEGER_LITERAL
                       | FLOAT_LITERAL'''  # Allowing float literals for range values based on BNF
    if p.slice[1].type == 'IDENTIFIER':
        p[0] = ('id', p[1])
    elif p.slice[1].type == 'INTEGER_LITERAL':
        p[0] = ('integer_literal', p[1])
    elif p.slice[1].type == 'FLOAT_LITERAL':
        p[0] = ('float_literal', p[1])

def p_while_statement(p):
    '''
    while_statement : WHILE LPAREN comp RPAREN block
    '''
    p[0] = ('while_loop', p[3], p[5])

# ----------------------------------------------------------------------
# ERROR HANDLING
# ----------------------------------------------------------------------

def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}' (type: {p.type}) at line {p.lineno}")
    else:
        print("Syntax error at EOF")

# Build the parser
parser = yacc.yacc()

# Example Usage (for testing the parser)
if __name__ == '__main__':
    # Sample code to parse
    code = """
    make x = 10
    make y = x + 5 * (2 / 1)
    if (y >= 15) then BEGIN
        log("Variable y is large")
        log(y)
        for i in 1, 10, 1 BEGIN
            log(i)
        END
    END else BEGIN
        log(false)
        log("y is not positive")
    END

    a = 20
    b = a + 5
    log(b)
    """

    # Use the lexer from lexer.py instead of creating a new one
    lexer.input(code)

    # Parse the input code
    result = parser.parse(code, lexer=lexer)
    print("Parsing successful!")    
    # You can print the AST (Abstract Syntax Tree) here if needed
    #import json
    #print(json.dumps(result, indent=2))
