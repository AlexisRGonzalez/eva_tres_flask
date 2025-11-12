from flask import Flask, render_template, request, redirect, url_for

# Inicializar la aplicación Flask
app = Flask(__name__)


# --- Ruta Principal: Menú ---
@app.route('/')
def index():
    """Muestra el menú principal con los botones."""
    return render_template('index.html')


# --- Ejercicio 1: Notas y Aprobación ---
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1_ruta():
    """Muestra el formulario (GET) o procesa las notas (POST)."""
    resultado = None

    if request.method == 'POST':
        try:
            # 1. Obtener y convertir datos
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            # 2. Calcular Promedio
            promedio = (nota1 + nota2 + nota3) / 3

            # 3. Determinar Estado (Promedio >= 40 Y Asistencia >= 75%)
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
            else:
                estado = "REPROBADO"

            resultado = {
                'promedio': promedio,
                'estado': estado
            }

        except ValueError:
            # Esto captura si el usuario envía texto en lugar de números
            return render_template('ejercicio1_form.html', error="Error: Por favor, ingrese solo números válidos.")

    # Renderiza la plantilla, con o sin resultado
    return render_template('ejercicio1_form.html', resultado=resultado)


# --- Ejercicio 2: Nombre más Largo ---
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2_ruta():
    """Muestra el formulario (GET) o procesa los nombres (POST)."""
    resultado = None

    if request.method == 'POST':
        # 1. Obtener datos (ya son strings)
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        nombres = [nombre1, nombre2, nombre3]

        # 2. Encontrar el nombre con la mayor longitud
        nombre_largo = ""
        cantidad_caracteres = 0

        # Recorremos la lista para comparar la longitud de cada nombre
        for nombre in nombres:
            if len(nombre) > cantidad_caracteres:
                cantidad_caracteres = len(nombre)
                nombre_largo = nombre

        resultado = {
            'nombre_largo': nombre_largo,
            'cantidad_caracteres': cantidad_caracteres
        }

    # Renderiza la plantilla, con o sin resultado
    return render_template('ejercicio2_form.html', resultado=resultado)


# --- Ejecutar la Aplicación ---
if __name__ == '__main__':
    # Configuración estándar para el desarrollo
    app.run(debug=True)