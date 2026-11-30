def tokenize(text):
    tk_list= []
    index= 0

    while index < len(text):
        current= text[index]
        if current == ' ':
            index +=1
            continue
        if current.isdigit():
            start= index
            while index < len(text) and text[index].isdigit():
                index +=1
            tk_list.append(("number",text[start:index]))

        if current in ["*", "-", "+", '/', '=', '(',')']:
                tk_list.append(("symbol", current))
                index +=1
    return tk_list

print(tokenize('12+34*2'))