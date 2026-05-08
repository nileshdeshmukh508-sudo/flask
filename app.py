from flask import Flask, render_template

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('home.html')

# Page 1
@app.route('/1')
def page1():
    return render_template('page1.html')

# Page 2
@app.route('/2')
def page2():
    return render_template('page2.html')

# Page 3
@app.route('/3')
def page3():
    return render_template('page3.html')

if __name__ == '__main__':
    app.run(debug=True)