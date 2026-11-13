from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem as TeamSystem

@flaskApp.post("/RetrieveStatistics")
def RetrieveStatistics():
	data : dict = request.json

	# Key: "team" for which team, valid options are "eagle", "raven", and "current"
	# Key: "field" for type of field, e.g. money, research 

	match data["field"]:
		case "money":
			match data["team"]:
				case "eagle":
					dic = {
						"value": TeamSystem.teamEagle.money
					}
					return dic.__str__(), 200
				case "raven":
					dic = {
						"value": TeamSystem.teamRaven.money
					}
					return dic.__str__(), 200
				case _:
					dic = {
						"value": TeamSystem.currentTurn.money
					}
					return dic.__str__(), 
		case "research":
			match data["team"]:
				case "eagle":
					dic = {
						"value": TeamSystem.teamEagle.researchPoints
					}
					return dic.__str__(), 200
				case "raven":
					dic = {
						"value": TeamSystem.teamRaven.researchPoints
					}
					return dic.__str__(), 200
				case _:
					dic = {
						"value": TeamSystem.currentTurn.researchPoints
					}
					return dic.__str__(), 
		case _:
			return 404

	return 200