from flask import request, make_response
import Backend.TeamSystem as TeamSystem

@StaticPage.flaskApp.route("/GetStatistics", methods = ["GET", "POST"])
def GetStatistics():
	if request.method == "POST":
		data : dict = request.json
		TeamSystem.currentTurn.money += data["value"]
		print(TeamSystem.currentTurn.money)
		return "{\"Status\": 201}", 201
	elif request.method == "GET":
		return make_response("<h1>Hey</h1>")
	return 200