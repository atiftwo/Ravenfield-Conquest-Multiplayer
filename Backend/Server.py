from flask import Flask

flaskApp = Flask(__name__, template_folder="App")

def Run(debugState):
	flaskApp.run(debug=debugState, host="0.0.0.0")