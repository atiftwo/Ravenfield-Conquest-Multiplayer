from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem.GameFunctions as GameFunctions
import Backend.TeamSystem.GameSettings as GameSettings
import json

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

@flaskApp.post("/MakeMove")
def MakeMove():
	fromMapName = request.json["from"]
	toMapName = request.json["to"]
	battalionsToMove = request.json["units"]
	lose = True if ("hasLost" in request.json and request.json["hasLost"] == True) else False

	GameFunctions.MakeMove(GameSettings.mapList[fromMapName], GameSettings.mapList[toMapName], battalionsToMove, lose)
	return {"status": 200}, 200

@flaskApp.get("/GetMapState")
def GetMapState():
	tmpDict = dict()
	for key, item in GameSettings.mapList.items():
		tmpDict.update({key: item.AsDict()})
	# dictAsStr = "{"
	# for key, item in GameSettings.mapList.items():
	# 	sampleDict = item.AsDict()
	# 	dictAsStr += f"\"{key}\": {sampleDict}"
	# dictAsStr += '}'
	return json.dumps(tmpDict), 200

@flaskApp.post("/IsMoveAllowed")
def IsMoveAllowed():
	fromMapName = request.json["from"]
	toMapName = request.json["to"]
	battalionsToMove = request.json["units"]

	return {"state": GameFunctions.IsMoveAllowed(GameSettings.mapList[fromMapName], GameSettings.mapList[toMapName], battalionsToMove)}, 200