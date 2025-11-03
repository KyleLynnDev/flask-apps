# run with: flask --app hello_flask --debug run 

from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

#from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def hello():
    return  'This is a simple Flask application.'

# @app.route('/welcome')
# def wc():
#     s1 = 'Welcome to my page! '
#     s2 = 'Have a nice day!'
#     return s1 + s2

# in hello_flask.py
@app.route('/mytemplate')
def t_test():
   return render_template('my_template_1.html')

@app.route('/kyle')
def helloKyle():
    return render_template('index.html')