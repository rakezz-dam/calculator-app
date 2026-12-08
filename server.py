from flask import Flask,request
from function import add,sub,mul,div

app = Flask(__name__)

@app.route('/operation',methods=['POST'])
def calculation():
    num1 = float(request.form['number1'])
    num2 = float(request.form['number2'])
    process = request.form['process']

    if process == 'add':
        return add(num1,num2)
    elif process == 'sub':
        return sub(num1,num2)
    elif process == 'mul':
            return mul(num1,num2)
    elif process == 'div':
            return div(num1,num2)
    else:
         return f'make sure tech process should be add,sub,mul,div'
app.run()