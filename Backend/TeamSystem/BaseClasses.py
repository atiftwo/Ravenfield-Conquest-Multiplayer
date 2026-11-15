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