from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem.Variables as Variables

@flaskApp.post("/EndTurn")
def EndTurn():
	Variables.EndTurn(request.json["team"])
	return f"{{\"status\": 200}}", 200

@flaskApp.post("/RetrieveStatistics")
def RetrieveStatistics():
	data : dict = {}
	if ("Get-Team-Statistics" in request.headers):
		team = Variables.teamEagle if request.json["team"] == "eagle" else Variables.teamRaven
		data.update({
			"money": team.money,
			"researchPoints": team.researchPoints,
			"totalBattalions": Variables.GetTeamBattalionsCount(team),
			"maxBattalions": Variables.maxBattalions
		})
		print(f"Team Money: {team.money}\nData: {data["money"]}")
	if ("Get-General-Statistics" in request.headers):
		data.update({
			"time": Variables.currentTime,
			"day": Variables.dayCounter,
			"currentTeam": Variables.teamInTurn.name
		})
	return data, 200

@flaskApp.post("/MoveBattalion")
def MoveBattalion():
	data : dict = request.json
	state = Variables.MakeMove(data["units"], Variables.mapList[data["from"]], Variables.mapList[data["to"]])
	return f"{{\"status\": 200}}", 200

@flaskApp.post("/GetCurrentTeam")
def GetCurrentTeam():
	return f"{{\"team\": \"{Variables.teamInTurn.name}\"}}", 200