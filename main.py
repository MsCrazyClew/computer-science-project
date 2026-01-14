from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    numbers = []
    for n in range(0, 16):
        numbers.append({
            'dec': n,
            'bin': bin(n)[2:],
            'oct': oct(n)[2:],
            'hex': hex(n)[2:].upper()
        })
    return render_template('index.html', numbers=numbers)

@app.route('/binary')
def binary():
    return render_template('binary.html')

@app.route('/octal')
def octal():
    return render_template('octal.html')

@app.route('/decimal')
def decimal():
    return render_template('decimal.html')

@app.route('/hexadecimal')
def hexadecimal():
    return render_template('hexadecimal.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)