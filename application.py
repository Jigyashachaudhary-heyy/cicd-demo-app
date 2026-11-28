from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <h1>CI/CD Pipeline Successfully Deployed!</h1>
    <p>Application deployed using AWS CI/CD Pipeline.</p>
    """

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)
