from flask import Flask, render_template, request

app = Flask(__name__)



@app.route('/login',methods=['GET','POST'])
def login(): # put application's code here
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'test' and password == 'a11111':
            return '登陆成功'
        else:
            error_msg='账号密码错误'
            return render_template('index.html', error=error_msg)
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
