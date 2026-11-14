from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystemVariables as TeamSystemVariables

@flaskApp.post("/EndTurn")
def EndTurn():
	TeamSystemVariables.EndTurn()
	return RetrieveStatistics()

@flaskApp.post("/RetrieveStatistics")
def RetrieveStatistics():
	data : dict = {}
	if ("Get-Current-Team-Statistics" in request.headers):
		team = TeamSystemVariables.teamEagle if request.json["team"] == "eagle" else TeamSystemVariables.teamRaven
		data.update({
			"money": team.money,
			"researchPoints": team.researchPoints,
			"battalionsCount": TeamSystemVariables.GetTeamBattalionsCount(team)
		})
	if ("Get-General-Statistics" in request.headers):
		data.update({
			"time": TeamSystemVariables.currentTime,
			"day": TeamSystemVariables.dayCounter,
			"currentTeam": TeamSystemVariables.currentTeam.displayName
		})
	return data, 200

@flaskApp.post("/MoveBattalion")
def MoveBattalion():
	data : dict = request.json
	TeamSystemVariables.MakeMove(data["units"], TeamSystemVariables.mapList[data["from"]], TeamSystemVariables.mapList[data["to"]])
	return "{}", 200