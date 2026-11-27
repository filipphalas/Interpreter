class Parser:
 #expression → term (("+" | "-") term)*
#term       → factor (("*" | "/") factor)*
#factor     → NUMBER | "-" factor | "(" expression ")"
#kinda like CFG in logic in cs
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        if self.pos <len(self.tokens):
            return self.tokens[self.pos]
   