from Backend.FlaskApp import flaskApp
from flask import request, make_response
import Backend.TeamSystem.GameFunctions as GameFunctions
import Backend.TeamSystem.GameSettings as GameSettings
import json

# Buy and sell upgrades


# Saving and loading


# Retrieval and End Turn

@flaskApp.get("/GetTeamStatistics/eagle")
def GetTeamStatisticsEagle():
	team = GameFunctions.GameSettings.teamEagle
	data = {
		"money": team.money,
		"researchPoints": team.researchPoints,
		"totalBattalions": GameFunctions.GetTeamBattalionsCount(team),
		"maxBattalions": GameFunctions.GameSettings.maxBattalions,
		"currentTime": GameFunctions.GameSettings.currentTime,
		"dayCounter": GameFunctions.GameSettings.dayCounter,
		"currentTeamInTurn": GameFunctions.GameSettings.teamInTurn.name
	}
	return data, 200
@flaskApp.get("/GetTeamStatistics/raven")
def GetTeamStatisticsRaven():
	team = GameFunctions.GameSettings.teamRaven
	data = {
		"money": team.money,
		"researchPoints": team.researchPoints,
		"totalBattalions": GameFunctions.GetTeamBattalionsCount(team),
		"maxBattalions": GameFunctions.GameSettings.maxBattalions,
		"currentTime": GameFunctions.GameSettings.currentTime,
		"dayCounter": GameFunctions.GameSettings.dayCounter,
		"currentTeamInTurn": GameFunctions.GameSettings.teamInTurn.name
	}
	return data, 200

@flaskApp.get("/GetMapEconomy")
def GetMapEconomy():
	dataDict = dict()
	for key, item in GameSettings.mapList.items():
		dataDict[key] = [item.moneyProduction, item.researchPointProduction, item.unitCost]
	return dataDict

@flaskApp.post("/EndTurn")
def EndTurn():
	GameFunctions.EndTurn(request.json["team"])
	return f"{{\"status\": 200}}", 200

@flaskApp.get("/GetCurrentTeam")
def GetCurrentTeam():
	return {"team": GameSettings.teamInTurn.name}, 200

# Board move related functions

changedMapTables = dict()

@flaskApp.post("/MakeMove")
def MakeMove():
	fromMapName = request.json["from"]
	toMapName = request.json["to"]
	battalionsToMove = request.json["units"]
	lose = True if ("hasLost" in request.json and request.json["hasLost"] == True) else False

	GameFunctions.MakeMove(GameSettings.mapList[fromMapName], GameSettings.mapList[toMapName], battalionsToMove, lose)
	
	changedMapTables[fromMapName] = 1
	changedMapTables[toMapName] = 1

	return {"status": 200}, 200

# OPTIMISE l8r
@flaskApp.get("/GetMapState/Full")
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

initialFetchDone = False
@flaskApp.get("/GetMapState/Changes")
def GetMapChanges():
	tmpDict = dict()
	for key in changedMapTables:
		tmpDict.update({key: GameSettings.mapList[key].AsDict()})
	if (tmpDict.__len__() == 0):
		return "{}", 200
	global initialFetchDone
	if (initialFetchDone):
		changedMapTables.clear()
		initialFetchDone = False
	else:
		initialFetchDone = True
	return json.dumps(tmpDict), 200

@flaskApp.post("/IsMoveAllowed")
def IsMoveAllowed():
	fromMapName = request.json["from"]
	toMapName = request.json["to"]
	battalionsToMove = request.json["units"]

	return {"state": GameFunctions.IsMoveAllowed(GameSettings.mapList[fromMapName], GameSettings.mapList[toMapName], battalionsToMove)}, 200

@flaskApp.post("/BuyUnits")
def BuyUnits():
	state = GameFunctions.BuyUnits(
		GameSettings.teamEagle if request.json["team"] == "eagle" else GameSettings.teamRaven,
		GameSettings.mapList[request.json["map"]]
	)
	if state:
		changedMapTables[request.json["map"]] = 1
		return {"bought": True}
	return {"bought": False}

# Weapon tree

@flaskApp.get("/GetWeaponTree")
def GetWeaponTree():
	return GameSettings.weaponsTree

@flaskApp.post("/BuyWeapon")
def BuyWeapon():
	return {"bought": (True if GameFunctions.BuyWeapon(
		GameSettings.teamEagle if request.json["team"] == "eagle" else GameSettings.teamRaven,
		request.json["weapon"]
	) else False)}

@flaskApp.post("/GetTeamWeaponTree")
def GetTeamWeaponTree():
	return GameSettings.teamEagle.weaponryList if request.json["team"] == "eagle" else GameSettings.teamRaven.weaponryList



@flaskApp.get("/GetVehicleTree")
def GetVehicleTree():
	return GameSettings.vehiclesTree

@flaskApp.post("/BuyVehicle")
def BuyVehicle():
	return {"bought": (True if GameFunctions.BuyVehicle(
		GameSettings.teamEagle if request.json["team"] == "eagle" else GameSettings.teamRaven,
		request.json["weapon"]
	) else False)}

@flaskApp.post("/GetTeamVehicleTree")
def GetTeamVehicleTree():
	return GameSettings.teamEagle.vehicleList if request.json["team"] == "eagle" else GameSettings.teamRaven.vehicleList


# Formatted

@flaskApp.post("/GetTeamVehicleTreeFormatted")
def GetTeamVehicleTreeFormatted():
	listOfItems = GameSettings.teamEagle.vehicleList if request.json["team"] == "eagle" else GameSettings.teamRaven.vehicleList
	
	builtString = ""
	for item in listOfItems:
		builtString += GameSettings.vehiclesTree[item]["name"] + ", "
	builtString = builtString[0:-2]

	return {"text": builtString}, 200

@flaskApp.post("/GetTeamWeaponTreeFormatted")
def GetTeamWeaponTreeFormatted():
	listOfItems = GameSettings.teamEagle.weaponryList if request.json["team"] == "eagle" else GameSettings.teamRaven.weaponryList
	
	builtString = ""
	for item in listOfItems:
		builtString += GameSettings.weaponsTree[item]["name"] + ", "
	builtString = builtString[0:-2]

	return {"text": builtString}, 200
