from tokenizer import tokenize
from parser import parse
from evaluator import evaluate

print(evaluate(parse(tokenize("(1 + 2) * 3"))))
print(evaluate(parse(tokenize("12 + 34 * 2"))))