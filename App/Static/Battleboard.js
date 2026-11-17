allMapsInBoard = document.querySelectorAll(".Map");
moveButton = document.querySelector("#moveButton");

mapTable = {
	// (mapName, occupyingTeam, battalionsCount, surroundingMaps):
	"eagleCitadel": ["eagleCitadel", "eagle", 2, {"rafts": 1, "tunnel": 1}],
	"rafts": ["rafts", "none", 0, {"eagleCitadel": 1, "desert": 1}],
	"tunnel": ["tunnel", "none", 0, {"eagleCitadel": 1, "archipelago": 1}],
	"desert": ["desert", "none", 0, {"desertHill": 1, "rafts": 1}],
	"archipelago": ["archipelago", "none", 0, {"twinIslands": 1, "tunnel": 1}],
	"desertHill": ["desertHill", "none", 0, {"ravenCitadel": 1, "desert": 1}],
	"twinIslands": ["twinIslands", "none", 0, {"ravenCitadel": 1, "archipelago": 1}],
	"ravenCitadel": ["ravenCitadel", "raven", 2, {"twinIslands": 1, "desertHill": 1}]
}

fromMap = {name: "", index: -1, battalionsToMove: 0};
toMap = {name: "", index: -1};

function Reset(map) {
	allMapsInBoard[map["index"]].children[0].classList.remove("Elevated");
	map["index"] = -1;
	map["name"] = "";
}

function ChooseMove(index, name) {
	console.log(`thisTeam: ${window.parent.thisTeam}\nfromMap["index"]: ${fromMap["index"]}\ntoMap["index"]: ${toMap["index"]}\nindex: ${index}\ntoMap["name"]: ${toMap["name"]}\nfromMap["name"]: ${fromMap["name"]}`);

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
	const result = (await fetch("MoveBattalion", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]})
	})).json();



	moveButton.style.display = "none";
	fromMap["battalionsToMove"] = 0;
	Reset(fromMap);
	Reset(toMap);
}

