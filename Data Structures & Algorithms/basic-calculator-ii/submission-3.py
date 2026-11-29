class Solution:
    def calculate(self, s: str) -> int:
        # number chars --> add to stack as integer 
        # subtraction --> pop integer --> append the inverted integer
        # evaluate multiplations/division immediately while building the stack 
        # take sum() of stack after stack built 
        # don't add + or - to stack 

        # strip s of whitespace 
        s = s.replace(" ", "")
        # initialize empty stack and i = 0 
        stack = []
        num = 0 
        op = '+'
        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)
            if (not ch.isdigit()) or i == len(s)-1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(num*-1)
                elif op == '*':
                    stack.append(stack.pop() * num)
                else: #ch == '/
                    stack.append(int(stack.pop() / num))
                op = ch
                num = 0
        
        # return sum of stack 
        return sum(stack)
            

        