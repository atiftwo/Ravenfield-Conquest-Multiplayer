from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem.GameFunctions as GameFunctions

@flaskApp.post("/EndTurn")
def EndTurn():
	GameFunctions.EndTurn(request.json["team"])
	return f"{{\"status\": 200}}", 200

@flaskApp.post("/RetrieveStatistics")
def RetrieveStatistics():
	team = GameFunctions.GameSettings.teamEagle if request.json["team"] == "eagle" else GameFunctions.GameSettings.teamRaven
	data = {
		"money": team.money,
		"researchPoints": team.researchPoints,
		"totalBattalions": GameFunctions.GetTeamBattalionsCount(team),
		"maxBattalions": GameFunctions.GameSettings.maxBattalions,
		"time": GameFunctions.GameSettings.currentTime,
		"day": GameFunctions.GameSettings.dayCounter,
		"currentTeam": GameFunctions.GameSettings.teamInTurn.name
	}
	return data, 200

@flaskApp.post("/MoveBattalion")
def MoveBattalion():
	data : dict = request.json
	state = GameFunctions.MakeMove(data["units"], GameFunctions.GameSettings.mapList[data["from"]], GameFunctions.GameSettings.mapList[data["to"]])
	return f"{{\"status\": 200}}", 200

@flaskApp.post("/GetCurrentTeam")
def GetCurrentTeam():
	return f"{{\"team\": \"{GameFunctions.GameSettings.teamInTurn.name}\"}}", 200

@flaskApp.get("/GetBattleboardState")
def GetBattleboardState():
	return GameFunctions.GameSettings.mapList