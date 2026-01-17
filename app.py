from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# Rutas que muestran el formulario (GET)
@app.route('/ej1')
def ej1():
    return render_template('ejercicio1.html')

@app.route('/ej2')
def ej2():
    return render_template('ejercicio2.html')

# Endpoints separados que procesan los formularios y vuelven a renderizar
@app.route('/process_ej1', methods=['POST'])
def process_ej1():
    # Obtener y validar entradas
    try:
        n1 = float(request.form.get('n1', '0'))
        n2 = float(request.form.get('n2', '0'))
        n3 = float(request.form.get('n3', '0'))
        asistencia = float(request.form.get('asistencia', '0'))
    except ValueError:
        error = "Entradas inválidas: asegúrate de ingresar números."
        return render_template('ejercicio1.html', error=error)

    # Validar rangos
    errores = []
    for i, val in enumerate((n1, n2, n3), start=1):
        if not (10 <= val <= 70):
            errores.append(f"Nota {i} fuera de rango (10-70).")
    if not (0 <= asistencia <= 100):
        errores.append("Asistencia fuera de rango (0-100).")

    if errores:
        return render_template('ejercicio1.html', error="; ".join(errores))

    promedio = (n1 + n2 + n3) / 3
    estado = "Aprobado" if (promedio >= 40 and asistencia >= 75) else "Reprobado"

    # Renderiza la misma plantilla del ejercicio con los resultados
    return render_template(
        'ejercicio1.html',
        resultado=True,
        promedio=round(promedio, 2),
        asistencia=round(asistencia, 2),
        estado=estado
    )

@app.route('/process_ej2', methods=['POST'])
def process_ej2():
    a = request.form.get('a', '').strip()
    b = request.form.get('b', '').strip()
    c = request.form.get('c', '').strip()

    # Validaciones básicas
    if not a or not b or not c:
        return render_template('ejercicio2.html', error="Ingresa los tres nombres (no vacíos).")

    # Determinar nombre más largo (si hay empate, devuelve el primero con esa longitud)
    nombres = [(a, len(a)), (b, len(b)), (c, len(c))]
    mayor = max(nombres, key=lambda x: x[1])

    return render_template(
        'ejercicio2.html',
        resultado=True,
        nombre=mayor[0],
        longitud=mayor[1]
    )

if __name__ == '__main__':
    app.run(debug=True)