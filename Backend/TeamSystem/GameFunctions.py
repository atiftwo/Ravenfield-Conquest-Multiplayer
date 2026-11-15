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

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in GameSettings.mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount