# written by B06DAN3L2
def compile (text):
    #parse text into tokens
    tokens = []
    flag = False
    for n in text:
        if flag:
            if n == "\n":
                flag = False
        elif n == "/" and tokens:
            if tokens[-2] == "/":
                tokens.pop()
                tokens.pop()
                flag = True
        elif n in [" "]: 
                tokens.append("")
        elif n in ["\n"]:
            tokens.append("NL")
            tokens.append("")
        elif n in "()[]{}=!+-*/<>|&^":
            tokens.append(n)
            tokens.append("")
        else:
            if tokens:
                if n != " ":
                    tokens[-1] += n
            else:
                tokens=[n]
    #merging/deleting redundant tokens
    i=0
    while (i<len(tokens)):
        if tokens[i]=="":
            tokens.pop(i)
        elif tokens[i]=="NL":
            tokens[i]=" "
        elif tokens[i-1]=="=" and tokens[i]=="=":
            tokens.pop(i)
            tokens[i-1]="=="
        elif tokens[i-1]=="!" and tokens[i]=="=":
            tokens.pop(i)
            tokens[i-1]="!="
        elif tokens[i-1]=="{" and tokens[i]==" ":
            tokens.pop(i)
            tokens[i-1]="{"
        elif tokens[i-1]==" " and tokens[i]=="}":
            tokens.pop(i)
            tokens[i-1]="}"
        else:
            i+=1
    # print (tokens)
    #variable/list management
    variables = []
    i=0
    while (i<len(tokens)):
        if tokens[i+1]=="=" and tokens[i] not in variables:
            flag = False
            for n in variables:
                if n[0]==tokens[i] and n[1]=="const":
                    flag = True
                    n[1] = "var"
                    n.pop()
                    break
            if flag:
                pass
            elif tokens[i+3]==" ":
                variables.append([tokens[i], "const", tokens[i+2]])
            elif tokens[i+2]=="[":
                variables.append([tokens[i], "list"])
            else:
                variables.append([tokens[i], "var"])
        while i<len(tokens) and tokens[i]!=" ":
            i+=1
        i+=1
    print (variables)
    #finding functions
    functions=[]
    i=0
    while (i<len(tokens)):
        
    #next: jump management
    #next: compiler

file = open("/home/b06dan3l2/Muzică/MicroOS/code.ms", "r")
compile(file.read())