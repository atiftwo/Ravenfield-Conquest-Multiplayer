class Team:
	displayName = "N/A"
	teamColour = 0xffffff

	money = 200
	researchPoints = 10
	upgradeList = {}

	def __init__(self, displayName, teamColour):
		self.displayName = displayName
		self.teamColour = teamColour

teamEagle = Team("Eagle", 0x0000ff)
teamRaven = Team("Raven", 0xff0000)
none = Team("Empty", 0x000000)

class Map:
	mapName = str()
	occupyingTeam = none
	battalions = 0

	surroundingMaps = set([str])

	moneyProduction = 0
	researchPointProduction = 0
	mobile = True

	def __init__(self, mapName, occupyingTeam, battalionsCount, cashProd, rpProd, surroundingMaps):
		self.mapName = mapName
		self.occupyingTeam = occupyingTeam
		self.battalions = battalionsCount
		self.moneyProduction = cashProd
		self.researchPointProduction = rpProd
		self.surroundingMaps = surroundingMaps
	
	def IsASurroundingMap(self, map):
		for item in self.surroundingMaps:
			if item == map:
				return True
		return False

mapList = {
	"eagleCitadel": Map("eagleCitadel", teamEagle, 2, 200, 0, {"rafts", "tunnel"}),
	"rafts": Map("rafts", none, 0, 0, 0, {"eagleCitadel", "temple"}),
	"tunnel": Map("tunnel", none, 0, 0, 0, {"eagleCitadel", "desert"}),
	"temple": Map("temple", none, 0, 0, 0, {"airfield", "rafts"}),
	"desert": Map("desert", none, 0, 0, 0, {"river", "tunnel"}),
	"airfield": Map("airfield", none, 0, 0, 0, {"ravenCitadel", "temple"}),
	"river": Map("river", none, 0, 0, 0, {"ravenCitadel", "desert"}),
	"ravenCitadel": Map("ravenCitadel", teamRaven, 2, 0, 0, {"river", "airfield"})
}

currentTurn = teamEagle
turnsMade = 0
currentTime = "Day"
dayCounter = 0

def MakeMove(battalionsToMove : int, fromMap : Map, toMap : Map):
	if (not toMap.mobile):
		return 1
	if (fromMap.occupyingTeam != currentTurn):
		return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		return 1
	if (fromMap.battalions < battalionsToMove):
		return 1

	if (toMap.occupyingTeam != currentTurn and toMap.occupyingTeam != none):
		if input("Battle time; is it a win? ").lower() == "yes":
			toMap.battalions = 0
		else:
			fromMap.battalions -= battalionsToMove
			return 0
	fromMap.battalions -= battalionsToMove
	toMap.occupyingTeam = currentTurn
	toMap.battalions += battalionsToMove
	toMap.mobile = False

def EndTurn():
	global currentTurn
	for mapName, mapType in mapList.items():
		mapType.mobile = True
		if(mapType.occupyingTeam == currentTurn):
			currentTurn.money += mapType.moneyProduction
			currentTurn.researchPoints += mapType.researchPointProduction
	currentTurn = teamEagle if currentTurn == teamRaven else teamRaven

	if (turnsMade == 0):
		return

	turnsMade += 1

	if (currentTime == "Night"):
		dayCounter += 1
	currentTime = "Night" if currentTime == "Afternoon" else ("Afternoon" if currentTurn == "Day" else "Day")