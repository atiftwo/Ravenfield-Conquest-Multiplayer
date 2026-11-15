from Backend.TeamSystem.BaseClasses import Team, Map

# Base settings
teamEagle = Team("eagle")
teamRaven = Team("raven")

maxBattalions = 15

# Context
teamInTurn = teamEagle
currentTime = "Day"
dayCounter = 0
turnsMade = 0

mapList = {
	# (mapName, occupyingTeam, battalionsCount, cashProd, rpProd, surroundingMaps):
	"eagleCitadel": Map("eagleCitadel", teamEagle, 2, 200, 4, {"rafts", "tunnel"}),
	"rafts": Map("rafts", None, 0, 100, 0, {"eagleCitadel", "temple"}),
	"tunnel": Map("tunnel", None, 0, 100, 0, {"eagleCitadel", "desert"}),
	"temple": Map("temple", None, 0, 200, 3, {"airfield", "rafts"}),
	"desert": Map("desert", None, 0, 200, 3, {"river", "tunnel"}),
	"airfield": Map("airfield", None, 0, 200, 3, {"ravenCitadel", "temple"}),
	"river": Map("river", None, 0, 100, 0, {"ravenCitadel", "desert"}),
	"ravenCitadel": Map("ravenCitadel", teamRaven, 2, 200, 4, {"river", "airfield"})
}

def EndTurn(team):
	global teamInTurn
	if (team != teamInTurn.name):
		return

	global mapList
	global turnsMade

	for mapName, mapType in mapList.items():
		if(mapType.occupyingTeam == teamInTurn):
			mapType.battalionsMobile = 3
			teamInTurn.money += mapType.moneyProduction
			teamInTurn.researchPoints += mapType.researchPointProduction

	teamInTurn = teamEagle if teamInTurn == teamRaven else teamRaven

	if (turnsMade == 0):
		return

	turnsMade += 1

	if (currentTime == "Night"):
		dayCounter += 1
	currentTime = "Night" if currentTime == "Afternoon" else ("Afternoon" if currentTime == "Day" else "Day")

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount

def MakeMove(battalionsToMove : int, fromMap : Map, toMap : Map):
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
