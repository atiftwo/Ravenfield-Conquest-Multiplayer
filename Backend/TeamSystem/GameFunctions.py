from Backend.TeamSystem.GameSettings import Team, Map
import Backend.TeamSystem.GameSettings as GameSettings

def EndTurn(team):
	if (team != GameSettings.teamInTurn.name):
		return
	for mapName, mapType in GameSettings.mapList.items():
		if (mapType.occupyingTeam == GameSettings.teamInTurn):
			mapType.battalionsMobile = mapType.battalions
			GameSettings.teamInTurn.money += mapType.moneyProduction
			GameSettings.teamInTurn.researchPoints += mapType.researchPointProduction

	GameSettings.teamInTurn = GameSettings.teamEagle if GameSettings.teamInTurn == GameSettings.teamRaven else GameSettings.teamRaven

	if (GameSettings.turnsMade == 0):
		GameSettings.turnsMade = 1
		return

	match GameSettings.currentTime:
		case "Night":
			GameSettings.dayCounter += 1
			GameSettings.currentTime == "Morning"
		case "Afternoon":
			GameSettings.currentTime = "Night"
		case "Morning":
			GameSettings.currentTime = "Afternoon"
		case _:
			GameSettings.currentTime = "Morning"

def IsMoveAllowed(fromMap : Map, toMap : Map, battalionsToMove):
	# if (fromMap.occupyingTeam != GameSettings.teamInTurn):
	# 	return 1
	if not toMap.IsASurroundingMap(fromMap.mapName):
		print("A")
		return 1

	if (fromMap.battalionsMobile < battalionsToMove):
		print("B")
		return 1
	if (fromMap.battalions < battalionsToMove):
		print("C")
		return 1

	if (toMap.occupyingTeam != GameSettings.teamInTurn and toMap.occupyingTeam != None):
		if (toMap.battalions == 0):
			return 0
		return 2
	
	return 0

def MakeMove(fromMap : Map, toMap : Map, battalionsToMove, lose=False):
	IsMoveAllowed(fromMap, toMap, battalionsToMove)
	fromMap.battalions -= battalionsToMove
	fromMap.battalionsMobile -= battalionsToMove

	if lose:
		return
	
	if toMap.occupyingTeam == fromMap.occupyingTeam:
		toMap.battalions += battalionsToMove
		if (toMap.isEngagementMap):
			toMap.battalionsMobile += battalionsToMove
	else:
		toMap.battalions = battalionsToMove
		toMap.battalionsMobile = 0
		toMap.occupyingTeam = fromMap.occupyingTeam

def GetTeamBattalionsCount(team : Team):
	overallCount = 0
	for item, mapType in GameSettings.mapList.items():
		if mapType.occupyingTeam == team:
			overallCount += mapType.battalions
	return overallCount

def BuyWeapon(team : Team, weaponName : str):
	weaponDict = GameSettings.weaponsTree[weaponName]
	moneyCost = weaponDict["moneyCost"]
	rpCost = weaponDict["researchPointCost"]

	if (team.money < moneyCost or team.researchPoints < rpCost):
		return False

	for key in weaponDict["dependency"]:
		if (key not in team.weaponryList):
			return False

	team.money -= moneyCost
	team.researchPoints -= rpCost

	team.weaponryList.append(weaponName)

	return True

def BuyVehicle(team : Team, weaponName : str):
	weaponDict = GameSettings.vehiclesTree[weaponName]
	moneyCost = weaponDict["moneyCost"]
	rpCost = weaponDict["researchPointCost"]

	if (team.money < moneyCost or team.researchPoints < rpCost):
		return False

	for key in weaponDict["dependency"]:
		if (key not in team.vehicleList):
			return False

	team.money -= moneyCost
	team.researchPoints -= rpCost

	team.vehicleList.append(weaponName)

	return True

def BuyUnits(team : Team, map : Map):
	if (map.occupyingTeam != GameSettings.teamInTurn or map.occupyingTeam != team or
		team.money < map.unitCost or map.battalions > 3):
			return False
		
	team.money -= map.unitCost
	map.battalions += 1
	map.battalionsMobile += 1
	return True