#importa para funciones 
from antlr4 import *
from ExprLexer import ExprLexer
#obtiene la entrada de datos, analiza el texto y lo separa en tokens
lexer = ExprLexer(InputStream(input("? ")))
#tooma los token y los guarda de una lista 
tokens=CommonTokenStream(lexer)
tokens.fill()

print(tokens)

for token in tokens.tokens:
    print("Texto: ", token.text)
    print("Linea: ", token.line)
    print("Columna: ", token.column)
    nombre_token = lexer.symbolicNames[token.type]
    print("Tipo : " + nombre_token)

    print("--------------------")

