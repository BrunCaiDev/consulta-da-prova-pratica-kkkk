from flask import Flask


def sistema_flask():
        app = Flask(__name__)


@Flask.route('/')
def home():
    return 'Seja bem vindo'



# CALCULA DA DORA
@Flask('/calculadora/soma/<int:n1>/<int:n2>') # definindo rota
def soma(n1,n2):
    # resultado = n1 + n2
    return f'Somando os valores {n1} e {n2} = {n1 + n2}'

@Flask.route('/calculadora/divisao/<int:n1>/<int:n2>') # definindo uma rota
def divisao(n1,n2):
    # resultado = n1 + n2
    if n2 == 0:
        return f'Esta invalido'
    else:
        return f'Somando os valores {n1} e {n2} = {n1 / n2}'

@Flask.route('/calculadora/multiplicacao/<int:n1>/<int:n2>') # definindo uma rota
def multiplicacao(n1,n2):
    # resultado = n1 + n2
    return f'Somando os valores {n1} e {n2} = {n1 * n2}'

@Flask.route('/calculadora/subtracao/<int:n1>/<int:n2>') # definindo uma rota
def subtracao(n1,n2):
    # resultado = n1 + n2
    return f'Somando os valores {n1} e {n2} = {n1 - n2}'





# PARA DEIXAR O CÓDIGO RODANDO
if __name__ == "__main__":
    Flask.run(debug=True)        
        








 
