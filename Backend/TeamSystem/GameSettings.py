class Team:
	name = "N/A"

	money = 250
	researchPoints = 10
	vehicleList = ["groundTransport", "mg"]
	weaponryList = ["standardIssue"]

	def __init__(self, name):
		self.name = name
		self.vehicleList = ["groundTransport", "mg"]
		self.weaponryList = ["standardIssue"]
		self.researchPoints = 10
		self.money = 250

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

currentTime = "Morning"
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

weaponsTree = {
	"standardIssue": {
		"name": "Standard Issue",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["garretGreaser", "resupply"],
		"dependency": [],
		"position": 0
	},
	"garretGreaser": {
		"name": "M1 Garret/Greaser",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": ["n357condor", "signalDmr", "dagger"],
		"dependency": ["standardIssue"],
		"position": 1
	},
	"resupply": {
		"name": "Resupply",
		"moneyCost": 0,
		"researchPointCost": 3,
		"unlocks": ["tacticalGrenade", "nightVision"],
		"dependency": ["standardIssue"],
		"position": 1
	},
	"dagger": {
		"name": "Dagger",
		"moneyCost": 20,
		"researchPointCost": 10,
		"unlocks": ["slamR"],
		"dependency": ["garretGreaser"],
		"position": 2
	},
	"signalDmr": {
		"name": "Signal DMR",
		"moneyCost": 50,
		"researchPointCost": 7,
		"unlocks": ["slamR", "slDefender", "patriot"],
		"dependency": ["garretGreaser"],
		"position": 2
	},
	"n357condor": {
		"name": ".357 Condor",
		"moneyCost": 20,
		"researchPointCost": 3,
		"unlocks": [],
		"dependency": ["garretGreaser"],
		"position": 2
	},
	"nvGoggles": {
		"name": "Night Vision",
        "moneyCost": 50,
        "researchPointCost": 3,
        "unlocks": ["suppressors"],
		"dependency": ["resupply"],
        "position": 2
    },
	"tacticalGrenade": {
		"name": "Tactical Grenades",
        "moneyCost": 20,
        "researchPointCost": 5,
        "unlocks": ["thumper"],
		"dependency": ["resupply"],
        "position": 2
    },
    "patriot": {
		"name": "Patriot",
        "moneyCost": 100,
        "researchPointCost": 15,
        "unlocks": ["patriotGl", "reconLrr"],
		"dependency": ["signalDmr"],
        "position": 3
    },
    "slDefender": {
		"name": "SL-Defender",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["reconLrr", "automatico"],
		"dependency": ["signalDmr"],
        "position": 3
    },
    "slamR": {
		"name": "Slam-R",
        "moneyCost": 50,
        "researchPointCost": 10,
        "unlocks": [],
		"dependency": ["signalDmr", "dagger"],
        "position": 3
    },
    "patriotGl": {
		"name": "Patriot GL",
        "moneyCost": 200,
        "researchPointCost": 10,
        "unlocks": [],
		"dependency": ["patriot", "thumper"],
        "position": 4
    },
	"reconLrr": {
		"name": "Recon LRR",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["scalpel"],
		"dependency": ["patriot", "slDefender"],
        "position": 4
    },
	"automatico": {
		"name": "Automatico",
        "moneyCost": 100,
        "researchPointCost": 7,
        "unlocks": [],
		"dependency": ["slDefender"],
        "position": 4
    },
	"scalpel": {
		"name": "Scalpel",
        "moneyCost": 200,
        "researchPointCost": 20,
        "unlocks": [],
		"dependency": ["reconLrr"],
        "position": 4
    },
    "thumper": {
		"name": "Thumper",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["patriotGl"],
		"dependency": ["tacticalGrenade"],
        "position": 3
    },
	"suppressors": {
		"name": "Suppressors",
        "moneyCost": 20,
        "researchPointCost": 5,
        "unlocks": [],
		"dependency": ["nvGoggles"],
        "position": 3
    }
}

vehiclesTree = {
	"groundTransport": {
		"name": "Ground Transport",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["rhino", "buzzard", "razorbackMg", "prowler"],
		"dependency": [],
		"position": 0
	},
	"mg": {
		"name": "MG Turret",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["razorbackMg", "antiTankTurret"],
		"dependency": [],
		"position": 0
	},
	"prowler": {
		"name": "Prowler",
		"moneyCost": 50,
		"researchPointCost": 5,
		"unlocks": ["mudskipper"],
		"dependency": ["groundTransport"],
		"position": 1
	},
	"mudskipper": {
		"name": "Mudskipper",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["prowler"],
		"position": 2
	},
	"rhino": {
		"name": "Rhino",
		"moneyCost": 50,
		"researchPointCost": 10,
		"unlocks": ["attackBoat", "cassowary"],
		"dependency": ["groundTransport"],
		"position": 1
	},
	"attackBoat": {
		"name": "Attack Boat",
		"moneyCost": 100,
		"researchPointCost": 10,
		"unlocks": [],
		"dependency": ["rhino"],
		"position": 2
	},
	"buzzard": {
		"name": "Buzzard",
		"moneyCost": 50,
		"researchPointCost": 10,
		"unlocks": ["cassowary", "blackbird"],
		"dependency": ["groundTransport"],
		"position": 1
	},
	"cassowary": {
		"name": "Cassowary",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["buzzard"],
		"position": 2
	},
	"blackbird": {
		"name": "Blackbird",
		"moneyCost": 100,
		"researchPointCost": 10,
		"unlocks": ["raptor"],
		"dependency": ["buzzard"],
		"position": 2
	},
	"raptor": {
		"name": "Raptor",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["blackbird"],
		"position": 3
	},
	"razorbackMg": {
		"name": "Razorback MG",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": [],
		"dependency": ["mg", "groundTransport"],
		"position": 1
	},
	"antiTankTurret": {
		"name": "Anti-Tank Turret",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": ["antiAirTurrent"],
		"dependency": ["mg"],
		"position": 1
	},
	"antiAirTurrent": {
		"name": "Anti-Air Turret",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": [],
		"dependency": ["antiTankTurret"],
		"position": 2
	}
}
