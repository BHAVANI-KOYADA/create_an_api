from flask import Flask, request, jsonify
#FLASK is a micro web framework for Python
#request is used to handle incoming HTTP requests
#jsonify is used to convert Python dictionaries to JSON responses

app = Flask(__name__)

# Example route 
# @app.route('/')
# def home():
#     return "Welcome to the Flask API!"

#Get request example
@app.route('/get-user/<user_id>')
def get_user(user_id):
    # Simulate fetching user data from a database
    user_data = {
        "user_id": user_id,
        "name": "Alice",
        "email": "alice.random@gmail.com"
    }
    
    extra = request.args.get("extra")
    if extra :
        user_data["extra"] = extra

    return jsonify(user_data), 200

@app.route('/create-user', methods=['POST'])
def create_user():
        data = request.get_json()

        return jsonify(data), 201

# Most command HTTP methods - GET, POST, PUT, DELETE
if __name__ == '__main__':
    app.run(debug=True)