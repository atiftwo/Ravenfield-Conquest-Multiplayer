class Team:
	name = "N/A"

	money = 250
	researchPoints = 10
	upgradeList = {}

	def __init__(self, name):
		self.name = name
class Map:
	mapName = str()
	occupyingTeam = None
	battalions = 0

	surroundingMaps = set([str])

	moneyProduction = 0
	researchPointProduction = 0
	battalionsMobile = 3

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
	
	def AsDict(self):
		d = self.__dict__
		d["occupyingTeam"] = d["occupyingTeam"].__str__()
		return d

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