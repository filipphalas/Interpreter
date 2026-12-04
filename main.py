from tokenizer import tokenize
from parser import parse
from evaluator import evaluate



while True:
    text= input('terp>')
    if text =='exit':
        break
    if text == '':
        continue

    try:
        result = evaluate(parse(tokenize(text)))
        print(result)
    except (SyntaxError, ZeroDivisionError, ValueError) as e:
        print("Error:", e)