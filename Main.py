from Backend.FlaskApp import flaskApp
from sys import argv

import Backend.StaticPage
import Backend.TeamSystem.Network

if __name__ == "__main__":
	flaskApp.run(debug = (False if "--public" in argv else True), host = "0.0.0.0", use_reloader=False)