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

	cashProduction = 0
	researchPointProduction = 0

	def __init__(self, mapName, occupyingTeam, battalionsCount, cashProd, rpProd, surroundingMaps):
		self.mapName = mapName
		self.occupyingTeam = occupyingTeam
		self.battalions = battalionsCount
		self.cashProduction = cashProd
		self.researchPointProduction = rpProd
		self.surroundingMaps = surroundingMaps
	
	def IsASurroundingMap(self, map):
		for item in self.surroundingMaps:
			if item == map:
				return True
		return False

mapList = {
	"eagleCitadel": Map("eagleCitadel", teamEagle, 2, 0, 0, {"rafts", "tunnel"}),
	"rafts": Map("rafts", none, 0, 0, 0, {"eagleCitadel", "temple"}),
	"tunnel": Map("tunnel", none, 0, 0, 0, {"eagleCitadel", "desert"}),
	"temple": Map("temple", none, 0, 0, 0, {"airfield", "rafts"}),
	"desert": Map("desert", none, 0, 0, 0, {"river", "tunnel"}),
	"airfield": Map("airfield", none, 0, 0, 0, {"ravenCitadel", "temple"}),
	"river": Map("river", none, 0, 0, 0, {"ravenCitadel", "desert"}),
	"ravenCitadel": Map("ravenCitadel", teamRaven, 2, 0, 0, {"river", "airfield"})
}

currentTurn = teamEagle

while True:
	userInput = input(f"Make a move, {currentTurn.displayName}: ")
	if (userInput.lower() == "quit" or userInput.lower() == "exit"):
		break

	parameters = userInput.split(" ")
	parameters[0] = parameters[0].lower()

	if (parameters[0] == "move"):
		if (parameters[1] == "help"):
			print("Valid parameters: [help/no. of units to move] [from (map name)] [to (map name)]")
			continue

		fromMap = mapList[parameters[2]]
		if (fromMap.occupyingTeam != currentTurn):
			print("Not your team's territory")
			continue

		toMap = mapList[parameters[3]]
		if not toMap.IsASurroundingMap(parameters[2]):
			print("Can't fly over tiles, gotta take the pathway, mate")
			continue

		unitCount = int(parameters[1])
		if (fromMap.battalions < unitCount):
			print("Can't move; not enough battalions")
			continue

		if (toMap.occupyingTeam != currentTurn and toMap.occupyingTeam != none):
			if input("Battle time; is it a win? ").lower() == "yes":
				toMap.battalions = 0
			else:
				fromMap.battalions -= unitCount
				continue
		fromMap.battalions -= unitCount
		toMap.occupyingTeam = currentTurn
		toMap.battalions += unitCount

	elif (parameters[0] == "print"):
		print(mapList)
		continue

	elif (parameters[0] == "end"):
		# Add money based on calculations
		currentTurn = teamRaven if currentTurn == teamEagle else teamEagle
		continue
