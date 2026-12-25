from flask import Flask, render_template

app = Flask(__name__)

@app.route('/hello/')
def hello_world1():
    return 'Hi my name is someone'

if __name__ == '__main__':
    app.run(debug=True)
