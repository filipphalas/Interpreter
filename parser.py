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
        return None

    
    def advance(self):
        token = self.peek()
        self.pos +=1
        return token 

    def match(self, *symbols):
        token= self.peek()
        if token is not None and token[0] == 'symbol' and token[1] in symbols:
            return self.advance()[1]
        return None

    def parse(self):
        tree= self.expression()
        if self.peek() is not None:
            raise SyntaxError(f"Bad token:{self.peek()}")
        return tree
    
    def expression(self):
        left= self.term()
        while True:
            op = self.match('+', "-")
            if op is None:
                return left
            right = self.term()
            left = ('op', op ,left,right)

    def term(self):
        left= self.factor()
        while True:
            op = self.match("*", "/")
            if op is None:
                return left
            right= self.factor()
            left=('op', op,left,right)

    def factor(self):
        token = self.peek()
        if token is None:
            raise SyntaxError("Unexpected end of input")

        if token[0] == "number":
            self.advance()
            return ("num", float(token[1]))

        if self.match("-"):
            return ("neg", self.factor())

        if self.match("("):
            inside = self.expression()
            if not self.match(")"):
                raise SyntaxError("Expected ')'")
            return inside

        raise SyntaxError(f"Unexpected token: {token}")


def parse(tokens):
    return Parser(tokens).parse()


if __name__ == "__main__":
    tokens = [
        ("number", "12"), ("symbol", "+"),
        ("number", "34"), ("symbol", "*"), ("number", "2"),
    ]
    print(parse(tokens))
        
    


        


    

        
   