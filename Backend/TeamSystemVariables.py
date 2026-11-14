class Team:
	displayName = "N/A"
	teamColour = 0xffffff

	money = 250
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
	# (mapName, occupyingTeam, battalionsCount, cashProd, rpProd, surroundingMaps):
	"eagleCitadel": Map("eagleCitadel", teamEagle, 2, 200, 4, {"rafts", "tunnel"}),
	"rafts": Map("rafts", none, 0, 100, 0, {"eagleCitadel", "temple"}),
	"tunnel": Map("tunnel", none, 0, 100, 0, {"eagleCitadel", "desert"}),
	"temple": Map("temple", none, 0, 200, 3, {"airfield", "rafts"}),
	"desert": Map("desert", none, 0, 200, 3, {"river", "tunnel"}),
	"airfield": Map("airfield", none, 0, 200, 3, {"ravenCitadel", "temple"}),
	"river": Map("river", none, 0, 100, 0, {"ravenCitadel", "desert"}),
	"ravenCitadel": Map("ravenCitadel", teamRaven, 2, 200, 4, {"river", "airfield"})
}

currentTeam = teamEagle
currentTime = "Day"
dayCounter = 0

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount

def MakeMove(battalionsToMove : int, fromMap : Map, toMap : Map):
	if (not toMap.mobile):
		return 1
	if (fromMap.occupyingTeam != currentTeam):
		return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		return 1
	if (fromMap.battalions < battalionsToMove):
		return 1

	if (toMap.occupyingTeam != currentTeam and toMap.occupyingTeam != none):
		if input("Battle time; is it a win? ").lower() == "yes":
			toMap.battalions = 0
		else:
			fromMap.battalions -= battalionsToMove
			return 0
	fromMap.battalions -= battalionsToMove
	toMap.occupyingTeam = currentTeam
	toMap.battalions += battalionsToMove
	toMap.mobile = False

turnsMade = 0
def EndTurn():
	global currentTeam
	global turnsMade
	for mapName, mapType in mapList.items():
		mapType.mobile = True
		if(mapType.occupyingTeam == currentTeam):
			currentTeam.money += mapType.moneyProduction
			currentTeam.researchPoints += mapType.researchPointProduction
	currentTeam = teamEagle if currentTeam == teamRaven else teamRaven

	if (turnsMade == 0):
		return

	turnsMade += 1

	if (currentTime == "Night"):
		dayCounter += 1
	currentTime = "Night" if currentTime == "Afternoon" else ("Afternoon" if currentTeam == "Day" else "Day")