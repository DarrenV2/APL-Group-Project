You will provide an explanation on how a programming language reaches a result from the code and its results

## Overview

"myLang" is a general-purpose, procedural programming language. It is also a dynamically and strongly typed programming language. It has many of the same features as a typical general-purpose programming language

## Variables

Variables are declared and initialized by utilizing the "make" keyword, an identifier and an initial value:
```
make x = 5
```
This stores `5` in memory that is addressable via `x`

Variables can be reassigned if and only if they were declared previously:
```
make x = 5
x = 10
```

A variable is only accessible within a block it's defined in, as well as nested blocks within. This is referred to as the variable's scope

A block is defined as the contents between a pair of `begin` and `end` keywords appearing in that order
```
make x = 5

if (x == 5) then
begin
  make y = 10
  make x = y
end
```

Block-scoped variables can "shadow" variables in an outer scope. For example, if an identifier `x` was used for a variable with global scope, the identifier `x` can be used to define another variable within a more local scope

## Operators

This language supports these operators:
- Basic binary arithmetic operators: +, -, *, /, %
- Binary comparison operators: ==, !=, <, >, <=, >=
- Logical operators: not, and, or
- Compound assignment operators for left-hand side variables: +=, -=, */, /

## Data Types

### Boolean

A boolean is either `true` or `false`. This is the result of comparison operations

### String

A sequence of characters wrapped between two matching quotes ("" or ''). The addition (+) operation with two strings returns the concatenation of the two string operands

### Integer
A number (positive or negative) without a fraction component. All arithmetic operations apply and return integers

### Float

A floating-point number (positive or negative) with a fraction component. All arithmetic operations apply and return floats

## if/else

An if statement takes the form:
```
if condition_is_true then
begin
  code to run if condition is true
end
```

An else block is optional:
```
if condition_is_true then
begin
  code to run if condition is true
else
  code to run if condition is false
end
```

## Iteration

This language supports for loops:
```
for identifier in start, stop, step
begin

end
```

`step` is optional and is 1 by default

This language supports pre-condition while loops:
```
while condition_is_true
begin

end
```

## Logging / Printing

Any expression can be logged to the console of the program's output by using the `log()` function:
```
make x = 10
log("The result is: ")
log(x * 2)
```