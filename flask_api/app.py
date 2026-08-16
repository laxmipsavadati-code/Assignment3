from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api')
def api():
    with open('data.txt', 'r') as file:
      data = [line.strip() for  line
in file if line.strip()] 

    return jsonify(data)

if __name__ == '__main__':
     app.run(debug=True)











