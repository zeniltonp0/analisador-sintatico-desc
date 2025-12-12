import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

def tokenize(text):
    token_specification = [
        ('STRING', r'"[^"]*"|\'[^\']*\''),
        ('OP',     r'==|!=|>=|<=|>|<'),
        ('INT',    r'-?\d+'),
        ('VAR',    r'[a-zA-Z_][a-zA-Z0-9_ ]*'),
        ('SYMBOL', r'[\[\]:]'),             
        ('SKIP',   r'[ \t]+'),
        ('MISMATCH',r'.'),
    ]
    
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    tokens = []
    for mo in re.finditer(tok_regex, text):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'SKIP':
            continue
        elif kind == 'MISMATCH':
            raise RuntimeError(f'Caractere inesperado: {value!r}')
        elif kind == 'STRING':
        
            value = value[1:-1] 
            tokens.append(Token(kind, value))
        else:
            tokens.append(Token(kind, value))
    
    tokens.append(Token('EOF', '$'))
    return tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[0]

    def eat(self, token_type):
        
        if self.current_token.type == token_type:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
        else:
            raise Exception(f"Erro de Sintaxe: Esperado {token_type}, encontrado {self.current_token.type} ('{self.current_token.value}')")



    def parse(self):
        
        self.acesso()
        if self.current_token.type != 'EOF':
             raise Exception("Erro: Entrada não consumida totalmente.")
        return "Cadeia Aceita com Sucesso!"

    def acesso(self):
       
        self.eat('VAR')
        self.eat('SYMBOL') # Espera '['
        
        
        if self.tokens[self.pos-1].value != '[': 
             raise Exception("Esperado '['")

        self.indice()
        
        self.eat('SYMBOL') # Espera ']'
        if self.tokens[self.pos-1].value != ']': 
             raise Exception("Esperado ']'")

    def indice(self):
        
        token = self.current_token
        
        if token.type == 'INT':
            self.eat('INT')
            self.r_int()
        
        elif token.type == 'STRING':
            self.eat('STRING')
            self.r_str()
            
        elif token.type == 'SYMBOL' and token.value == ':':
            self.eat('SYMBOL') 
            self.r_colon()
            
        elif token.type == 'VAR':
            
            self.acesso()
            self.r_comp()
        else:
            raise Exception(f"Erro em INDICE: Token inesperado {token}")

    def r_int(self):
        
        if self.current_token.value == ':':
            self.eat('SYMBOL')
            self.int_opt()
        else:
            # epsilon
            pass

    def r_str(self):
        
        if self.current_token.value == ':':
            self.eat('SYMBOL')
            self.str_opt()
        else:
            # epsilon
            pass

    def r_colon(self):
        
        if self.current_token.type == 'INT':
            self.eat('INT')
        elif self.current_token.type == 'STRING':
            self.eat('STRING')
        else:
            # epsilon
            pass

    def r_comp(self):
        
        if self.current_token.type == 'OP':
            self.eat('OP')
            self.valor()
        else:
            # epsilon
            pass

    def valor(self):
        
        if self.current_token.type == 'INT':
            self.eat('INT')
        elif self.current_token.type == 'STRING':
            self.eat('STRING')
        elif self.current_token.type == 'VAR':
            self.acesso()
        else:
            raise Exception(f"Erro em VALOR: Esperado INT, STRING ou ACESSO, achou {self.current_token}")

    def int_opt(self):
        
        if self.current_token.type == 'INT':
            self.eat('INT')
        else:
            pass

    def str_opt(self):
        
        if self.current_token.type == 'STRING':
            self.eat('STRING')
        else:
            pass



cadeias_teste = [
    "dado[10]",  
    "col[\"A\"]",
    "val[0:5]",  
    "x[:\"F\"]", 
    "x[y[0]]",   
    "x[y[1]>9]"  
]

print("--- Iniciando Testes do Analisador Descendente Recursivo ---\n")

for i, cadeia in enumerate(cadeias_teste, 1):
    try:
        print(f"Testando Cadeia {i}: {cadeia}")
        tokens = tokenize(cadeia)
        print(f"Tokens: {tokens}")
        parser = Parser(tokens)
        resultado = parser.parse()
        print(f"Resultado: ✅ {resultado}")
    except Exception as e:
        print(f"Resultado: ❌ {e}")
    print("-" * 30)