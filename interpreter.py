# -*- coding: utf-8 -*-

import operator

# Import the lexer and parser from your project files
from lexer import tokens, reserved, lexer
from parser import parser

class Interpreter:
    def __init__(self):
        # Symbol table to store global variables and their values
        self.symbol_table = {}
        # Scope stack: each element is a dict for a block scope; bottom is global
        self.scope_stack = [self.symbol_table]
        # Output buffer to capture log statements
        self.output_buffer = []

        # Dictionary to map operators to Python functions
        self.operators = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv, # Use truediv for float division
            '%': operator.mod,
            '^': operator.pow,     # Exponentiation
            '>': operator.gt,
            '>=': operator.ge,
            '==': operator.eq,
            '<': operator.lt,
            '<=': operator.le,
            '!=': operator.ne,
        }

    def interpret(self, ast):
        """
        Starts the interpretation process from the root of the AST.
        """
        # Clear output buffer before interpreting
        self.output_buffer = []
        self.visit(ast)
        # Return the captured output
        return '\n'.join(self.output_buffer)

    def visit(self, node):
        """
        Generic visitor method that dispatches to specific visit_ methods
        based on the node type.
        """
        node_type = node[0]
        # Construct the method name, e.g., 'visit_program', 'visit_declaration'
        method_name = f'visit_{node_type}'
        # Get the corresponding method from the interpreter instance
        visitor_method = getattr(self, method_name, self.no_visit_method)
        return visitor_method(node)

    def no_visit_method(self, node):
        """
        Handles cases where a visit method for a node type is not defined.
        """
        raise Exception(f"No visit method for node type: {node[0]}")

    # ------------------------------------------------------------------
    # Visitor Methods for AST Nodes
    # ------------------------------------------------------------------

    def lookup(self, var_name):
        # Search from innermost to outermost scope
        for scope in reversed(self.scope_stack):
            if var_name in scope:
                return scope[var_name]
        raise NameError(f"Variable '{var_name}' is not defined.")

    def assign(self, var_name, value):
        # Assign to the innermost scope where the variable exists, else global
        for scope in reversed(self.scope_stack):
            if var_name in scope:
                scope[var_name] = value
                return
        # If not found, assign to the innermost (top) scope
        self.scope_stack[-1][var_name] = value

    def declare(self, var_name, value):
        # Always declare in the innermost (top) scope
        self.scope_stack[-1][var_name] = value

    def visit_program(self, node):
        """
        Visits the 'program' node, which contains a list of statements.
        """
        # Node structure: ('program', statement_list)
        statement_list = node[1]
        for statement in statement_list:
            self.visit(statement)

    def visit_declaration(self, node):
        """
        Visits a 'declaration' node to declare and initialize a variable.
        """
        # Node structure: ('declaration', 'variable_name', expr_ast)
        var_name = node[1]
        expr_ast = node[2]
        value = self.visit(expr_ast)
        self.declare(var_name, value)

    def visit_assignment(self, node):
        """
        Visits an 'assignment' node to update an existing variable.
        """
        # Node structure: ('assignment', 'variable_name', expr_ast)
        var_name = node[1]
        expr_ast = node[2]
        value = self.visit(expr_ast)
        self.assign(var_name, value)

    def visit_compound_assignment(self, node):
        var_name, op = node[1:-1]
        value = self.visit(node[-1])
        var_value = self.lookup(var_name)

        if op == "+=":
            self.assign(var_name, var_value + value)
        elif op == "-=":
            self.assign(var_name, var_value - value)
        elif op == "*=":
            self.assign(var_name, var_value * value)
        elif op == "/=":
            self.assign(var_name, var_value / value)

    def visit_binop(self, node):
        """
        Visits a 'binop' node to perform binary arithmetic operations.
        """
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
        """
        Visits a 'number' node to return its literal value.
        """
        # Node structure: ('number', value)
        return node[1]

    def visit_id(self, node):
        """
        Visits an 'id' node to retrieve the value of a variable from the symbol table.
        """
        # Node structure: ('id', 'identifier_name')
        var_name = node[1]
        return self.lookup(var_name)

    def visit_uminus(self, node):
        """
        Visits a 'uminus' node to apply unary negation.
        """
        # Node structure: ('uminus', expr_ast)
        value = self.visit(node[1])
        if not isinstance(value, (int, float)):
            raise TypeError(f"Unsupported type for unary minus: {type(value).__name__}")
        return -value

    def visit_not(self, node):
        comp = self.visit(node[1])
        return not comp

    def visit_logical(self, node):
        op = node[1]
        comps = [self.visit(comp) for comp in node[2:]]

        if op == "and":
            return comps[0] and comps[1]
        elif op == "or":
            return comps[0] or comps[1]

    def visit_comparison(self, node):
        """
        Visits a 'comparison' node to perform comparison operations.
        """
        # Node structure: ('comparison', 'operator', left_comp_ast, right_comp_ast)
        op_symbol = node[1]
        left_val = self.visit(node[2])
        right_val = self.visit(node[3])

        operation = self.operators.get(op_symbol)
        if not operation:
            raise ValueError(f"Unknown comparison operator: {op_symbol}")

        return operation(left_val, right_val)

    def visit_boolean_literal(self, node):
        """
        Visits a 'boolean_literal' node to return its literal value.
        """
        # Node structure: ('boolean_literal', value)
        return node[1] # Value is already True/False from lexer

    def visit_concat(self, node):
        left, right = node[1:]

        if not isinstance(left, str):
            left = self.visit(left)

        if not isinstance(right, str):
            right = self.visit(right)

        return str(left) + str(right)

    def visit_log(self, node):
        """
        Visits a 'log' node to print a value.
        """
        # Node structure: ('log', log_value_ast)
        log_value_ast = node[1]
        value = self.visit(log_value_ast)
        print(value)    # Print the value to the console
        self.output_buffer.append(str(value)) # Add to output buffer instead of printing

    def visit_string_literal(self, node):
        """
        Visits a 'string_literal' node to return its literal value.
        """
        # Node structure: ('string_literal', value)
        return node[1]

    def visit_integer_literal(self, node):
        """
        Visits an 'integer_literal' node to return its literal value.
        """
        # Node structure: ('integer_literal', value)
        return node[1]

    def visit_float_literal(self, node):
        """
        Visits a 'float_literal' node to return its literal value.
        """
        # Node structure: ('float_literal', value)
        return node[1]

    def visit_if(self, node):
        """
        Visits a simple 'if' statement.
        """
        # Node structure: ('if', condition_ast, then_block_ast)
        condition = self.visit(node[1])
        if condition:
            self.visit(node[2]) # Execute then_block

    def visit_if_else(self, node):
        """
        Visits an 'if-else' statement.
        """
        # Node structure: ('if_else', condition_ast, then_block_ast, else_block_ast)
        condition = self.visit(node[1])
        if condition:
            self.visit(node[2]) # Execute then_block
        else:
            self.visit(node[3]) # Execute else_block

    def visit_if_else_if(self, node):
        """
        Visits an 'if-else if' (nested if) statement.
        """
        # Node structure: ('if_else_if', condition_ast, then_block_ast, nested_if_ast)
        condition = self.visit(node[1])
        if condition:
            self.visit(node[2]) # Execute then_block
        else:
            self.visit(node[3]) # Execute the nested if_statement

    def visit_block(self, node):
        """
        Visits a 'block' node, executing all statements within it.
        """
        # Node structure: ('block', list_of_statements)
        statement_list = node[1]
        # Enter new block scope
        self.scope_stack.append({})
        try:
            for statement in statement_list:
                self.visit(statement)
        finally:
            # Exit block scope
            self.scope_stack.pop()

    def visit_while_loop(self, node):
        condition, block = node[1:]
        self.scope_stack.append({})

        try:
            while self.visit(condition):
                self.visit(block)
        finally:
            self.scope_stack.pop()

    def visit_for_loop(self, node):
        """
        Visits a 'for_loop' node to execute the loop.
        """
        # Node structure: ('for_loop', 'iterator_id', start_val_ast, end_val_ast, step_val_ast, block_ast)
        iterator_id = node[1]
        start_val = self.visit(node[2])
        end_val = self.visit(node[3])
        step_val = self.visit(node[4])
        loop_block_ast = node[5]

        # Ensure start, end, step are numbers
        if not all(isinstance(val, (int, float)) for val in [start_val, end_val, step_val]):
            raise TypeError("For loop range values must be numbers.")
        if step_val == 0:
            raise ValueError("For loop step cannot be zero.")

        # Enter loop scope
        self.scope_stack.append({})
        try:
            current_val = start_val
            while (step_val > 0 and current_val <= end_val) or (step_val < 0 and current_val >= end_val):
                self.scope_stack[-1][iterator_id] = current_val # Assign current loop value to iterator variable
                self.visit(loop_block_ast) # Execute the block
                current_val += step_val
        finally:
            self.scope_stack.pop()

# --- Example Usage ---
if __name__ == '__main__':
    # Sample program code
    code = """
    make myNum = 10
    make myFloat = 5.5
    make result = myNum + myFloat * 2 / 5
    log("Result of arithmetic:")
    log(result) # Expected: 10 + 11 / 5 = 10 + 2.2 = 12.2


    """

    # Use the lexer from lexer.py
    lexer.input(code)

    # Parse the code to get the AST
    print("--- Parsing Program ---")
    ast = parser.parse(code, lexer=lexer)
    if ast:
        print("AST generated successfully.")
        # Create an interpreter instance and run the program
        print("\n--- Running Program ---")
        interpreter = Interpreter()
        try:
            interpreter.interpret(ast)
            print("\n--- Program Finished ---")
            print("Final Symbol Table:", interpreter.symbol_table)
        except Exception as e:
            print(f"\n--- Runtime Error: {e} ---")
    else:
        print("Parsing failed. No AST to interpret.")