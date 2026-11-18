from Backend.TeamSystem.GameSettings import Team, Map
import Backend.TeamSystem.GameSettings as GameSettings

def EndTurn(team):
	if (team != GameSettings.teamInTurn.name):
		return

	for mapName, mapType in GameSettings.mapList.items():
		if (mapType.occupyingTeam == GameSettings.teamInTurn):
			mapType.battalionsMobile = 3
			GameSettings.teamInTurn.money += mapType.moneyProduction
			GameSettings.teamInTurn.researchPoints += mapType.researchPointProduction

	GameSettings.teamInTurn = GameSettings.teamEagle if GameSettings.teamInTurn == GameSettings.teamRaven else GameSettings.teamRaven

def IsMoveAllowed(fromMap : Map, toMap : Map, battalionsToMove):
	if (not toMap.battalionsMobile):
		return 1
	# if (fromMap.occupyingTeam != GameSettings.teamInTurn):
	# 	return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		return 1
	if (fromMap.battalions < battalionsToMove):
		return 1

	if (toMap.occupyingTeam != GameSettings.teamInTurn and toMap.occupyingTeam != None):
		return 2
	
	return 0

def MakeMove(fromMap : Map, toMap : Map, battalionsToMove, lose=False):
	fromMap.battalions -= battalionsToMove
	if lose:
		return
	toMap.occupyingTeam = fromMap.occupyingTeam
	toMap.battalions += battalionsToMove
	if (not toMap.isEngagementMap):
		toMap.battalionsMobile = False

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in GameSettings.mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount