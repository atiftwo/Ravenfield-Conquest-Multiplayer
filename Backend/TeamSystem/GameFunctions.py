from Backend.TeamSystem.GameSettings import Team, Map
import Backend.TeamSystem.GameSettings as GameSettings

def EndTurn(team):
	if (team != GameSettings.teamInTurn.name):
		return
	for mapName, mapType in GameSettings.mapList.items():
		if (mapType.occupyingTeam == GameSettings.teamInTurn):
			mapType.battalionsMobile = mapType.battalions
			GameSettings.teamInTurn.money += mapType.moneyProduction
			GameSettings.teamInTurn.researchPoints += mapType.researchPointProduction

	GameSettings.teamInTurn = GameSettings.teamEagle if GameSettings.teamInTurn == GameSettings.teamRaven else GameSettings.teamRaven

	if (GameSettings.turnsMade == 0):
		GameSettings.turnsMade = 1
		return
	if (GameSettings.currentTime == "Night"):
		GameSettings.dayCounter += 1
		GameSettings.currentTime == "Day"
		return
	GameSettings.currentTime = "Night" if GameSettings.currentTime == "Afternoon" else "Afternoon"

def IsMoveAllowed(fromMap : Map, toMap : Map, battalionsToMove):
	# if (fromMap.occupyingTeam != GameSettings.teamInTurn):
	# 	return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		return 1

	if (fromMap.battalionsMobile < battalionsToMove):
		return 1
	if (fromMap.battalions < battalionsToMove):
		return 1

	if (toMap.occupyingTeam != GameSettings.teamInTurn and toMap.occupyingTeam != None):
		if (toMap.battalions == 0):
			return 1
		return 2
	
	return 0

def MakeMove(fromMap : Map, toMap : Map, battalionsToMove, lose=False):
	fromMap.battalions -= battalionsToMove
	fromMap.battalionsMobile -= battalionsToMove

	if lose:
		return
	
	if toMap.occupyingTeam == fromMap.occupyingTeam:
		toMap.battalions += battalionsToMove
		if (toMap.isEngagementMap):
			toMap.battalionsMobile += battalionsToMove
	else:
		toMap.battalions = battalionsToMove
		toMap.battalionsMobile = 0
		toMap.occupyingTeam = fromMap.occupyingTeam

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in GameSettings.mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount