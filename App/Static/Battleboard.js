let allMapsInBoard = document.querySelectorAll(".Map");
let moveButton = document.querySelector("#moveButton");

let mapTable = {
	// (mapName, occupyingTeam, battalionsCount, surroundingMaps, elementIndex, mobileUnits):
	"eagleCitadel": ["eagleCitadel", "eagle", 2, {"island": 1,"riverDelta": 1}, 0, 2],
	"island": ["island", "none", 0, {"eagleCitadel": 1,"tunnel": 1}, 1, 0],
	"riverDelta": ["riverDelta", "none", 0, {"eagleCitadel": 1,"rafts": 1}, 2, 0],
	"tunnel": ["tunnel", "none", 0, {"island": 1,"coastline": 1,"dustbowl": 1}, 3, 0],
	"rafts": ["rafts", "none", 0, {"eagleCitadel": 1,"frozenTemple": 1,"dustbowl": 1}, 4, 0],
	"frozenTemple": ["frozenTemple", "none", 0, {"rafts": 1,"glacier": 1}, 5, 0],
	"dustbowl": ["dustbowl", "none", 0, {"desertHill": 1,"twinIslands": 1,"tunnel": 1,"rafts": 1,"glacier": 1}, 6, 0],
	"glacier": ["glacier", "none", 0, {"frozenTemple": 1,"mountainPass": 1,"dustbowl": 1}, 7, 0],
	"coastline": ["coastline", "none", 0, {"twinIslands": 1,"tunnel": 1}, 8, 0],
	"mountainPass": ["mountainPass", "none", 0, {"desertHill": 1,"glacier": 1}, 9, 0],
	"desertHill": ["desertHill", "none", 0, {"canyon": 1,"dustbowl": 1,"mountainPass": 1}, 10, 0],
	"twinIslands": ["twinIslands", "none", 0, {"archipelago": 1,"dustbowl": 1,"coastline": 1}, 11, 0],
	"canyon": ["canyon", "none", 0, {"ravenCitadel": 1,"desertHill": 1}, 12, 0],
	"archipelago": ["archipelago", "none", 0, {"ravenCitadel": 1,"twinIslands": 1}, 13, 0],
	"ravenCitadel": ["ravenCitadel", "raven", 2, {"archipelago": 1,"canyon": 1}, 14, 2]
}

let lastOpenedMenu = null;
async function SetActionMenu() {
	let html = "\n<div class=\"ActionMenu\">" +
	"\n	<h3>+4 Research. +$200 Money</h3>" +
	"\n	<button>Select</button>" +
	"\n	<button style=\"display: none;\">Buy Unit</button>" +
	"\n</div>";

	const result = await (await fetch("GetMapEconomy", {
		method: "GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json();

	mapTableKeys = Object.keys(mapTable);
	allMapsInBoard.forEach((element, elementIndex) => {
		element.innerHTML = element.innerHTML + html;

		let child0 = element.children[2];
		// console.log(child0);

		child0.style.display = "none";
		element.addEventListener('click', (e) => {
			if (lockControls) return;
			if (lastOpenedMenu != null && lastOpenedMenu != child0) lastOpenedMenu.style.display = "none";
			lastOpenedMenu = child0;
			child0.style.display = (child0.style.display == 'none') ? 'block' : 'none';
		});

		let currentMapName = mapTableKeys[elementIndex];
		let currentResult = result[currentMapName];

		child0.children[0].innerHTML = `+${currentResult[1]} Research. +$${currentResult[0]} Money`;

		child0.children[1].addEventListener('click', (e) => {
			ChooseMove(elementIndex, currentMapName);
		});

		if (currentResult[2] != 0) {
			let child2 = child0.children[2];
			child2.style.display = "block";
			child2.innerHTML = `Buy Unit ($${currentResult[2]})`;
			child2.addEventListener('click', (e) => {BuyUnits(currentMapName)});
		}
	});
}


function UpdateBoardSingleMapGUI(mapName) {
	let occupiant = mapTable[mapName][1];
	let unitCount = mapTable[mapName][2];
	let mobileUnits = mapTable[mapName][5];

	let mapIndex = mapTable[mapName][4];
	let mapElement = allMapsInBoard[mapIndex].children[0];

	if (occupiant == "none") {
		mapElement.classList.remove("Raven");
		mapElement.classList.remove("Eagle");
	} else {
		mapElement.classList.remove((occupiant == "raven") ? "Eagle" : "Raven");
		mapElement.classList.add((occupiant == "eagle") ? "Eagle" : "Raven");
	}
	mapElement.innerHTML = `${mobileUnits}<p>/${unitCount}</p>`;

	if (mobileUnits == 0)
		mapElement.classList.add("Immobile");
	else
		mapElement.classList.remove("Immobile");
}
async function UpdateBoardState(newTable) {
	let newTableKeys = Object.keys(newTable);
	newTableKeys.forEach((key, index) => {
		mapTable[key][1] = newTable[key]["occupyingTeam"];
		mapTable[key][2] = newTable[key]["battalions"];
		mapTable[key][5] = newTable[key]["battalionsMobile"];
		UpdateBoardSingleMapGUI(key);
	});
}

async function SyncMapTableFully() {
	const result = await (await fetch("GetMapState/Full", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json();
	UpdateBoardState(result);
}
async function SyncMapTableChanges() {
	const result = await (await fetch("GetMapState/Changes", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json();

	UpdateBoardState(result);
}

let fromMap = {name: "", index: -1, battalionsToMove: 0};
let toMap = {name: "", index: -1};

function Reset(map) {
	allMapsInBoard[map["index"]].children[0].classList.remove("Elevated");
	map["index"] = -1;
	map["name"] = "";
}
function ResetBothMaps() {
	Reset(fromMap);
	Reset(toMap);
	fromMap = {name: "", index: -1, battalionsToMove: 0};
	toMap = {name: "", index: -1};
}
function ChooseMove(index, name) {
	// console.log(`thisTeam: ${thisTeam}\nfromMap["index"]: ${fromMap["index"]}\ntoMap["index"]: ${toMap["index"]}\nindex: ${index}\ntoMap["name"]: ${toMap["name"]}\nfromMap["name"]: ${fromMap["name"]}`);
	if (lockControls) return;

	function Set(map) {
		map["index"] = index;
		map["name"] = name;
		allMapsInBoard[map["index"]].children[0].classList.add("Elevated");
	}
	
	if (fromMap["index"] == -1) {
		if (mapTable[name][1] != thisTeam)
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

async function MakeMoveBattleCompletion(winner) {
	if (winner == thisTeam)
		bodyJson = JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]});
	else
		bodyJson = JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"], "hasLost": true});

	battleStatusMenu.style.display = "none";

	await fetch("MakeMove", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: bodyJson
	})
	await SyncMapTableChanges();
	ResetBothMaps();
}

const b_vehiclesRaven = document.querySelector("#b_vehiclesRaven");
const b_weaponsRaven = document.querySelector("#b_weaponsRaven");

const b_vehiclesEagle = document.querySelector("#b_vehiclesEagle");
const b_weaponsEagle = document.querySelector("#b_weaponsEagle");

async function MakeMove() {
	if (lockControls) return;

	const isMoveAllowed = await (await fetch("IsMoveAllowed", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]})
	})).json();

	// 0 = True, 1 = False, 2 = Battle
	switch (isMoveAllowed["state"]) {
		case 0:
		await fetch("MakeMove", {
			method:"POST",
			headers: {"Content-type": "Application/json; charset=UTF-8"},
			body: JSON.stringify({"from": fromMap["name"], "to": toMap["name"], "units": fromMap["battalionsToMove"]})
		});
		await SyncMapTableChanges();
		ResetBothMaps();
		break;

		case 2:
		//GetTeamWeaponTree
		function QuickFetch(address, team) {
			return (fetch(address, {
				method: "POST",
				headers: {"Content-type": "Application/json; charset=UTF-8"},
				body: JSON.stringify({"team": team})
			})).then(response => response.json()).then(data => data["text"]);
		};

		b_vehiclesEagle.innerHTML = (await QuickFetch("GetTeamVehicleTreeFormatted", "eagle"));
		b_weaponsEagle.innerHTML = (await QuickFetch("GetTeamWeaponTreeFormatted", "eagle"));

		b_vehiclesRaven.innerHTML = (await QuickFetch("GetTeamVehicleTreeFormatted", "raven"));
		b_weaponsRaven.innerHTML = (await QuickFetch("GetTeamWeaponTreeFormatted", "raven"));

		battleStatusMenu.style.display = "block";
		break;

		default:
		ResetBothMaps();
		break;
	}

	moveButton.style.display = "none";
}


async function BuyUnits(mapName) {
	const result = await ((await fetch("BuyUnits", {
		method: "POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"team": thisTeam, "map": mapName})
	})).json());

	if (result["bought"] != true) return;

	await SyncMapTableChanges();
	await SyncStatistics();
}