allMapsInBoard = document.querySelectorAll(".Map");
moveButton = document.querySelector("#moveButton");

mapTable = {
	// (mapName, occupyingTeam, battalionsCount, surroundingMaps):
	"eagleCitadel": ["eagleCitadel", "eagle", 2, {"rafts": 1, "tunnel": 1}, 0],
	"rafts": ["rafts", "none", 0, {"eagleCitadel": 1, "desert": 1}, 1],
	"tunnel": ["tunnel", "none", 0, {"eagleCitadel": 1, "archipelago": 1}, 2],
	"desert": ["desert", "none", 0, {"desertHill": 1, "rafts": 1}, 3],
	"archipelago": ["archipelago", "none", 0, {"twinIslands": 1, "tunnel": 1}, 4],
	"desertHill": ["desertHill", "none", 0, {"ravenCitadel": 1, "desert": 1}, 5],
	"twinIslands": ["twinIslands", "none", 0, {"ravenCitadel": 1, "archipelago": 1}, 6],
	"ravenCitadel": ["ravenCitadel", "raven", 2, {"twinIslands": 1, "desertHill": 1}, 7]
}

function SetBoardMapState(map, occupiant, unitCount) {
	mapTable[map][1] = occupiant;
	mapTable[map][2] = unitCount;

	index = mapTable[map][4];
	elem= allMapsInBoard[index].children[0];
	if (occupiant == "none") {
		elem.classList.remove("Raven");
		elem.classList.remove("Eagle");
	} else {
		elem.classList.remove((occupiant == "raven") ? "Eagle" : "Raven");
		elem.classList.add((occupiant == "eagle") ? "Eagle" : "Raven");
	}
	elem.innerHTML = unitCount;
}
async function SyncMapTableFully() {
	const result = await (await fetch("GetMapState", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json();

	mapTableKeys = Object.keys(mapTable);
	for (i = 0; i < 8; ++i) {
		curKeyName = mapTableKeys[i];
		mapTable[curKeyName][1] = result[curKeyName]["occupyingTeam"];
		mapTable[curKeyName][2] = result[curKeyName]["battalions"];

		SetBoardMapState(curKeyName, result[curKeyName]["occupyingTeam"], result[curKeyName]["battalions"]);
	}
}

fromMap = {name: "", index: -1, battalionsToMove: 0};
toMap = {name: "", index: -1};

function Reset(map) {
	allMapsInBoard[map["index"]].children[0].classList.remove("Elevated");
	map["index"] = -1;
	map["name"] = "";
}

function ChooseMove(index, name) {
	// console.log(`thisTeam: ${window.parent.thisTeam}\nfromMap["index"]: ${fromMap["index"]}\ntoMap["index"]: ${toMap["index"]}\nindex: ${index}\ntoMap["name"]: ${toMap["name"]}\nfromMap["name"]: ${fromMap["name"]}`);

	function Set(map) {
		map["index"] = index;
		map["name"] = name;
		allMapsInBoard[map["index"]].children[0].classList.add("Elevated");
	}
	
	if (fromMap["index"] == -1) {
		if (mapTable[name][1] != window.parent.thisTeam)
			return;
		Set(fromMap);
		fromMap["battalionsToMove"] = 1;
		moveButton.innerHTML = "Move (1)";
	}
	else if (fromMap["index"] == index) {
		if (fromMap["battalionsToMove"] < mapTable[fromMap["name"]][2]) {
			fromMap["battalionsToMove"] += 1;
			moveButton.innerHTML = `Move (${fromMap["battalionsToMove"]})`;
			return;
		}
		Reset(fromMap);
		fromMap["battalionsToMove"] = 0;
		if (toMap["index"] != -1) {
			moveButton.style.display = "none";
			Reset(toMap);
		}
	} else if (toMap["index"] == -1 && name in mapTable[fromMap["name"]][3]) {
		Set(toMap);
		moveButton.style.display = "block";
	} else if (toMap["index"] == index) {
		moveButton.style.display = "none";
		Reset(toMap);
	} else if (name in mapTable[fromMap["name"]][3]) {
		Reset(toMap);
		Set(toMap);
	}
}

async function MakeMove() {
	const result = await (await fetch("IsMoveAllowed", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]})
	})).json();

	// 0 = True, 1 = False, 2 = Battle
	switch (result["state"]) {
		case 0:
		await fetch("MakeMove", {
			method:"POST",
			headers: {"Content-type": "Application/json; charset=UTF-8"},
			body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]})
		})
		SetBoardMapState(fromMap["name"], window.parent.thisTeam, mapTable[fromMap["name"]][2] - fromMap["battalionsToMove"]);
		SetBoardMapState(toMap["name"], window.parent.thisTeam, fromMap["battalionsToMove"]);
		break;

		case 2:
		document.querySelector(".DimmerBox").classList.remove("Invisible");

		changed = false;
		winState = false;
		function SetBattleWinnerEagle() {
			winState = (window.parent.thisTeam == "eagle") ? true : false;
			changed = true;
		}
		function SetBattleWinnerRaven() {
			winState = (window.parent.thisTeam == "raven") ? true : false;
			changed = true;
		}

		// FREEZES
		document.querySelector("#Battlestate").children[1].addEventListener("click", SetBattleWinnerEagle);
		document.querySelector("#Battlestate").children[2].addEventListener("click", SetBattleWinnerRaven);

		while (!changed) {continue;}

		await fetch("MakeMove", {
			method:"POST",
			headers: {"Content-type": "Application/json; charset=UTF-8"},
			body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"], "hasLost": winState})
		});

		SetBoardMapState(fromMap["name"], mapTable[fromMap["name"]][2] - fromMap["battalionsToMove"]);
		if (winState)
			SetBoardMapState(toMap["name"], window.parent.thisTeam, fromMap["battalionsToMove"]);

		document.querySelector("#Battlestate").children[1].removeEventListener("click", SetBattleWinnerEagle);
		document.querySelector("#Battlestate").children[2].removeEventListener("click", SetBattleWinnerRaven);

		document.querySelector(".DimmerBox").classList.add("Invisible");
		break;

		default:
		console.log("err");
		break;
	}

	moveButton.style.display = "none";
	fromMap["battalionsToMove"] = 0;
	Reset(fromMap);
	Reset(toMap);
}

SyncMapTableFully();