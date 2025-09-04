from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/") # defaults to methods=['GET']
def home():
    # return "Hello, World!" # return a HTML response
    # return "<h1>Hello, World!</h1>" # return a HTML response
    # return {"message": "Hello, World!"} # return a JSON response
    data = jsonify(message="Hello, World!") # return a JSON response
    return (data, 200)  # returning response with status code

# Run the application if the script is executed directly by python
if __name__ == '__main__':
    app.run(debug=True) # Enable debug mode like how flask --app server.py --debug run works