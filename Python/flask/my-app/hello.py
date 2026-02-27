from flask import Flask, render_template, url_for, request
from datetime import datetime
app = Flask(__name__)
app.config.from_mapping(
    SECRET_KEY = "dev"
)

#filtros personalizados
@app.add_template_filter
def today(date):
    return date.strftime('%d-%m-%y')

#Funcion personalizada
@app.add_template_global
def repet(s,n):
    return s * n

@app.route('/')
def index():
    print(url_for('index'))
    print(url_for('hello'))
    print(url_for('code', code ='print("hola")'))
    name = "Luis"
    friends = ['Alan',"Joel","Pedro"]
    date = datetime.now()
    return render_template('index.html', name=name, friends = friends, date = date) #repet= repet)
#string
#int
#float
#path
#uuid
@app.route('/hello')
@app.route('/hello/<string:name>')
@app.route('/hello/<string:name>/<int:age>')
@app.route('/hello/<string:name>/<int:age>/<email>')
def hello(name = None,age= None, email = None):
    my_data = {
        'name':name,
        'age':age,
        'email':email
    }
    return render_template('hello.html', data = my_data)

from markupsafe import escape

@app.route('/code/<path:code>')
def code(code):
    return f'<code>{escape(code)}</code>'

#crear formulario wtform
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length

#Registar usuario 
class RegisterForm(FlaskForm):
    username = StringField("Nombre de Usuario: ", validators=[DataRequired(), Length(min = 4, max=25)])
    password = PasswordField("Password: ", validators=[DataRequired(), Length(min = 6, max=40)])
    submit = SubmitField("Registrar")

@app.route("/auth/register", methods=['GET',"POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        return f'Nombre de usuario {username}, Contraseña: {password}'
    # if request.method == 'POST':
    #     username = request.form['username']
    #     password = request.form['password']
    #     if len(username) >= 4 and len(username) <= 25 and len(password) >= 6 and len(password) <=40:
    #         return f'Nombre de usuario {username}, Contraseña: {password}'
    #     else:
    #         error = """Nombre de usuario debe tener entre 4 y 25 caracteres y
    #         La constraseña debe tener entre 6 y 40 caracteres."""
    #         return render_template('auth/register.html', form = form,error=error)
    return render_template('auth/register.html', form = form)