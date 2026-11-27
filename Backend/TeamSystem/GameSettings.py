class Team:
	name = "N/A"

	money = 250
	researchPoints = 10
	vehicleList = {}
	upgradeList = {}

	def __init__(self, name):
		self.name = name
class Map:
	mapName = str()
	occupyingTeam = None

	battalions = 0
	battalionsMobile = 0

	surroundingMaps = set([str])

	moneyProduction = 0
	researchPointProduction = 0

	isEngagementMap = False
	unitCost = 0

	def __init__(self, mapName, occupyingTeam, battalionsCount, cashProd, rpProd, surroundingMaps, engagementMap):
		self.mapName = mapName
		self.occupyingTeam = occupyingTeam
		self.battalions = battalionsCount
		self.moneyProduction = cashProd
		self.researchPointProduction = rpProd
		self.surroundingMaps = surroundingMaps
		self.battalionsMobile = battalionsCount
		self.isEngagementMap = engagementMap
		self.unitCost = 0
	
	def IsASurroundingMap(self, map):
		for item in self.surroundingMaps:
			if item == map:
				return True
		return False
	
	def AsDict(self):
		d = dict()
		d.update(self.__dict__)
		d["occupyingTeam"] = "none" if (d["occupyingTeam"] == None ) else d["occupyingTeam"].name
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
	"eagleCitadel": Map("eagleCitadel", teamEagle, 2, 200, 4, ["rafts", "tunnel"], False),
	"rafts": Map("rafts", None, 0, 100, 0, ["eagleCitadel", "desert"], True),
	"tunnel": Map("tunnel", None, 0, 100, 0, ["eagleCitadel", "archipelago"], True),
	"desert": Map("desert", None, 0, 200, 3, ["desertHill", "rafts"], False),
	"archipelago": Map("archipelago", None, 0, 200, 3, ["twinIslands", "tunnel"], False),
	"desertHill": Map("desertHill", None, 0, 200, 3, ["ravenCitadel", "desert"], True),
	"twinIslands": Map("twinIslands", None, 0, 100, 0, ["ravenCitadel", "archipelago"], True),
	"ravenCitadel": Map("ravenCitadel", teamRaven, 2, 200, 4, ["twinIslands", "desertHill"], False)
}

mapList["eagleCitadel"].unitCost = 100
mapList["archipelago"].unitCost = 200
mapList["ravenCitadel"].unitCost = 100