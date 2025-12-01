from flask import Flask
from flask_cors import CORS
from hi import hi

app = Flask(__name__)
CORS(app)




@app.route('/')
def index():
    a=hi()
    print(a)

    return a


if __name__ == '__main__':
    app.run(debug=True)
    








