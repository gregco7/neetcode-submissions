class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        # given an array of strings `tokens` that represent a valid arithmetic expression in RPN
        # RPN, Reverse Polish Notation: a mathematical notation in which operators follow their operands.

        # return the integer that represents the evaluation of the expression.

        # The operands may be integers or the results of other operations.
        # the operators include + - * /
        # assume that division between integers always truncates toward zero

        # ex 1: tokens=["2","1","+","3","*"] -> 9
        # ex 2: tokens=["4","13","5","/","+"] -> 6

        # any operator ...  -> (rest) operator (first number after thats not taken)
        # optimal is o(n) time and o(n) space so, we can employ a data structure here as well.

        # put operators onto a stack (in/reverse order?), then do arithmetic left to right?

        # ex 1. stack/tokens = ['*', '+'] / ["2", "1", "3"] reverse order
        # ex 2. stack/tokens = ['+', '/'] / ["4","13", "5"] reverse order
        
        # pop() +, use 2 & 1 -> 3
        # pop() *, use 3 & 3 -> 9 works (reverse, logical)

        # pop() /, use 4 and 13 -> 0 (nope)
        # pop() +, use 0 and 5 -> 5

        # what if we try putting numbers onto the stack?

        # [2]
        # [2 1]
        # [3]
        # [3 3]
        # [9] good

        # [4]
        # [4 13]
        # [4 13 5]
        # [4 2]
        # [6] good

        # so the methodology here is: one loop, append numbers to a stack.
        # if you hit an operand, pop the first two numbers from the stack and do the arithmetic.
        

        stack = []

        for c in tokens:
            if c == "+":
                stack.append(stack.pop() + stack.pop())
            elif c == "-":
                s1, s2 = stack.pop(), stack.pop()
                stack.append(s2 - s1)
            elif c == "*":
                stack.append(stack.pop() * stack.pop())
            elif c == "/":
                s1, s2 = stack.pop(), stack.pop()
                stack.append(int(s2 / s1))
            else:
                stack.append(int(c))

        return stack[0]
        

            
            









        


        