from Backend.TeamSystem.GameSettings import Team, Map
import Backend.TeamSystem.GameSettings as GameSettings

def EndTurn(team):
	if (team != GameSettings.teamInTurn.name):
		return

	for mapName, mapType in GameSettings.mapList.items():
		if(mapType.occupyingTeam == GameSettings.teamInTurn):
			mapType.battalionsMobile = 3
			GameSettings.teamInTurn.money += mapType.moneyProduction
			GameSettings.teamInTurn.researchPoints += mapType.researchPointProduction

	GameSettings.teamInTurn = GameSettings.teamEagle if GameSettings.teamInTurn == GameSettings.teamRaven else GameSettings.teamRaven

def MakeMove(fromMap, toMap, battalionsToMove):
	global teamInTurn
	if (not toMap.battalionsMobile):
		return 1
	if (fromMap.occupyingTeam != teamInTurn):
		return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		return 1
	if (fromMap.battalions < battalionsToMove):
		return 1

	if (toMap.occupyingTeam != teamInTurn and toMap.occupyingTeam != None):
		if input("Battle time; is it a win? ").lower() == "yes":
			toMap.battalions = 0
		else:
			fromMap.battalions -= battalionsToMove
			return 0
	fromMap.battalions -= battalionsToMove
	toMap.occupyingTeam = teamInTurn
	toMap.battalions += battalionsToMove
	toMap.battalionsMobile = False

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in GameSettings.mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount