from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem as TeamSystem

@flaskApp.post("/RetrieveStatistics")
def RetrieveStatistics():
	data : dict = request.json

	# Keys: "field" for type of field, e.g. money, research 

	match data["data"]

	return 200