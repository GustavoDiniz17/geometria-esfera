from flask import Flask, request, jsonify, render_template
import math

app = Flask(__name__)

def calcular_esfera(a, b, c, r):
    passos = []
    r_quadrado = r**2

    equacao_str = f"(x - {a})² + (y - {b})² + (z - {c})² = {r_quadrado:.2f}"
    passos.append(f"Passo 1: Equação Padrão da Esfera.")
    passos.append(f"Centro: ({a}, {b}, {c}), Raio: {r}")
    passos.append(f"Equação Resultante: {equacao_str}")

    volume = (4/3) * math.pi * (r**3)
    passos.append("---")
    passos.append(f"Passo 2: Cálculo do Volume (V = 4/3 * π * r³).")
    passos.append(f"V = (4/3) * {math.pi:.4f} * ({r}³) = {volume:.4f}")

    area = 4 * math.pi * (r**2)
    passos.append("---")
    passos.append(f"Passo 3: Cálculo da Área da Superfície (A = 4 * π * r²).")
    passos.append(f"A = 4 * {math.pi:.4f} * ({r}²) = {area:.4f}")

    return {
        'equacao': equacao_str,
        'volume': volume,
        'area': area,
        'passos': passos
    }


@app.route('/')
def index():

    return render_template('index.html')

@app.route('/esfera', methods=['POST'])
def handle_esfera():

    try:
        dados = request.get_json()

        a = float(dados.get('a', 0.0))
        b = float(dados.get('b', 0.0))
        c = float(dados.get('c', 0.0))
        r = float(dados.get('r', 0.0))

        if r <= 0:
             return jsonify({'error': 'O raio deve ser um valor positivo.'}), 400

        resultados = calcular_esfera(a, b, c, r)
        return jsonify(resultados)
    
    except Exception as e:
  
        return jsonify({'error': f'Erro no processamento: {e}'}), 400

if __name__ == '__main__':
    # Roda o servidor Flask em http://127.0.0.1:5000/
    app.run(debug=True)