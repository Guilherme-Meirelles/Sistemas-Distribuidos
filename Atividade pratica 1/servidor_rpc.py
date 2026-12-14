from xmlrpc.server import SimpleXMLRPCServer

ENDERECO = "127.0.0.1"
PORTA= 8000


#implementar funcoes RPC
def somar(a, b):
    return a + b;

def subtracao(a, b):
    return a - b

def multiplicar(a, b):
    return a * b;

def divisao(a, b):
    return a / b;

servidor = SimpleXMLRPCServer( (ENDERECO, PORTA) )
servidor.register_function(somar, "somar")
servidor.register_function(multiplicar, "multiplicar")
servidor.register_function(subtracao, "subtracao")
servidor.register_function(divisao, "divisao")
#implementar registros das funcoes

print("Servidor RPC iniciado.")
print("Aguardando requisições...")

servidor.serve_forever()
