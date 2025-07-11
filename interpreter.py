import operator
from parser import parser
from lexer import lexer

class Interpreter():
    def __init__(self, ast):
        self.ast = ast
        self.output = []
        self.symbol_table = {}
        self.operators = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '%': operator.mod,
            '^': operator.pow,
            '>': operator.gt,
            '>=': operator.ge,
            '==': operator.eq,
            '<': operator.lt,
            '<=': operator.le,
            '!=': operator.ne,
        }

    def interpret(self):
        # try:
        #     self.visit(self.ast)
        #     return '\n'.join(self.output)
        # except Exception:
        #     self.output.append("An error occurred")
        #     return '\n'.join(self.output)

        self.visit(self.ast)
        return '\n'.join(self.output)

    def visit(self, node):
        node_type = node[0]

        # Obtain the method, e.g., 'visit_program', 'visit_declaration'
        method_name = f'visit_{node_type}'
        visitor_method = getattr(self, method_name, self.no_visit_method)
        return visitor_method(node)
    
    def no_visit_method(self, node):
        raise Exception(f"No visit method for node type: {node[0]}")
    
    # AST Node Visit Methods

    def visit_program(self, node):
        # Node structure: ('program', statement_list)
        statement_list = node[1]
        for statement in statement_list:
            self.visit(statement)

    def visit_declaration(self, node):
        # Node structure: ('declaration', 'variable_name', expr_ast)
        var_name, expr_ast = node[1:]
        value = self.visit(expr_ast)
        self.symbol_table[var_name] = value

    def visit_assignment(self, node):
        # Node structure: ('assignment', 'variable_name', expr_ast)
        var_name, expr_ast = node[1:]

        if var_name not in self.symbol_table:
            raise NameError(f"Variable '{var_name}' not declared before assignment.")
        
        value = self.visit(expr_ast)
        self.symbol_table[var_name] = value

    def visit_binop(self, node):
        # Node structure: ('binop', 'operator', left_operand_ast, right_operand_ast)
        op_symbol = node[1]
        left_val = self.visit(node[2])
        right_val = self.visit(node[3])

        # Ensure types are compatible for arithmetic operations
        if not isinstance(left_val, (int, float)) or not isinstance(right_val, (int, float)):
            raise TypeError(f"Unsupported operand types for '{op_symbol}': {type(left_val).__name__} and {type(right_val).__name__}")

        operation = self.operators.get(op_symbol)
        if not operation:
            raise ValueError(f"Unknown operator: {op_symbol}")

        return operation(left_val, right_val)
    
    def visit_number(self, node):
        # Node structure: ('number', value)
        return node[1]
    
    def visit_id(self, node):
        # Node structure: ('id', 'identifier_name')
        var_name = node[1]

        if var_name not in self.symbol_table:
            raise NameError(f"Variable '{var_name}' is not defined.")
        
        return self.symbol_table[var_name]
    
    def visit_uminus(self, node):
        # Node structure: ('uminus', expr_ast)
        value = self.visit(node[1])
        if not isinstance(value, (int, float)):
            raise TypeError(f"Unsupported type for unary minus: {type(value).__name__}")
        return -value
    
    def visit_comparison(self, node):
        # Node structure: ('comparison', 'operator', left_comp_ast, right_comp_ast)
        op_symbol = node[1]
        left_val = self.visit(node[2])
        right_val = self.visit(node[3])

        operation = self.operators.get(op_symbol)
        if not operation:
            raise ValueError(f"Unknown comparison operator: {op_symbol}")

        return operation(left_val, right_val)
    
    def visit_boolean_literal(self, node):
        # Node structure: ('boolean_literal', value)
        return node[1] # Value is already True/False from lexer
    
    def visit_log(self, node):
        # Node structure: ('log', log_value_ast)
        log_value_ast = node[1]
        value = self.visit(log_value_ast)
        self.output.append(str(value))
        print(value) # Prints the evaluated value

    def visit_string_literal(self, node):
        # Node structure: ('string_literal', value)
        return node[1]

    def visit_integer_literal(self, node):
        # Node structure: ('integer_literal', value)
        return node[1]

    def visit_float_literal(self, node):
        # Node structure: ('float_literal', value)
        return node[1]

    def visit_block(self, node):
        # Node structure: ('block', list_of_statements)
        statement_list = node[1]
        for statement in statement_list:
            self.visit(statement)

    def visit_if(self, node):
        # Node structure: ('if', condition_ast, then_block_ast)
        condition = self.visit(node[1])
        if condition:
            self.visit(node[2]) # Execute then_block

if __name__ == "__main__":
    code = """
make x = 5
log("Hi")
log(x * 2)

if ((5 * 2 == 10) == true) then
begin
    log("x*2 is indeed 10")
end

"""

    lexer.input(code)
    result = parser.parse(code, lexer=lexer)
    interpreter = Interpreter(result)
    interpreter.interpret()

    print(interpreter.output)
