from flask import Flask, render_template, request
import re

app = Flask(__name__)

PR = ['for']
sim = ['=', ';', '+', '(', ')', '<', '>', '=']
ID = ['i']
num = ['0', '1', '2', '3', '4']

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = []
    cont_R = 0
    cont_S = 0
    cont_I = 0
    cont_N = 0
    cont_T = 0

    if request.method == 'POST':
        txt = request.form['texto']

        tokens = re.findall(r'[a-zA-Z_]\w*|\d+|[=;+()<>]', txt)

        for token in tokens:
            cont_T += 1
            tipo = {"Reservada": "", "Simbolo": "", "Numero": "", "Identificador": ""}

            if token.lower() in PR:
                tipo["Reservada"] = "X"
                cont_R += 1
            elif token in sim:
                tipo["Símbolo"] = "X"
                cont_S += 1
            elif token in num:
                tipo["Número"] = "X"
                cont_N += 1
            elif token.lower() in ID:
                tipo["Identificador"] = "X"
                cont_I += 1
            else:
                tipo["Identificador"] = "X"  
                cont_I += 1

            resultado.append({"token": token, **tipo})

    return render_template(
             "index.html",
        resultado=resultado,
        contadores={
            "Reservadas": cont_R,
            "Simbolos": cont_S,
            "Numeros": cont_N,
            "Identificadores": cont_I,
            "Total": cont_T
        }
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)
