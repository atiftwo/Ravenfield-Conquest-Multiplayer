thisTeam = "eagle";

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

fromMapIndex = -1;
fromMapName = "";
battalionsToMove = 0;

toMapIndex = -1;
toMapName = "";
function ChooseMove(index, name) {
	console.log(`thisTeam: ${thisTeam}\nfromMapIndex: ${fromMapIndex}\ntoMapIndex: ${toMapIndex}\nindex: ${index}\ntoMapName: ${toMapName}\nfromMapName: ${fromMapName}`);
	if (fromMapIndex == -1 && mapTable[name][1] == thisTeam) {
		fromMapIndex = index;
		fromMapName = name;
		allMapsInBoard[fromMapIndex].children[0].classList.add("Elevated");
		battalionsToMove = 1;
		moveButton.innerHTML = `Move (${battalionsToMove})`;
	} else if (fromMapIndex == index) {
		if (battalionsToMove < mapTable[fromMapName][2]) {
			battalionsToMove += 1;
			moveButton.innerHTML = `Move (${battalionsToMove})`;
			return;
		}

		battalionsToMove = 0;
		allMapsInBoard[fromMapIndex].children[0].classList.remove("Elevated");
		fromMapIndex = -1;
		fromMapName = "";
		if (toMapIndex != -1) {
			moveButton.style.display = "none";
			allMapsInBoard[toMapIndex].children[0].classList.remove("Elevated");
			toMapIndex = -1;
			toMapName = "";
		}
	} else if (toMapIndex == -1 && name in mapTable[name][3]) {
		toMapIndex = index;
		toMapName = name;
		allMapsInBoard[toMapIndex].children[0].classList.add("Elevated");
		moveButton.style.display = "block";
	} else if (toMapIndex == index) {
		moveButton.style.display = "none";
		allMapsInBoard[toMapIndex].children[0].classList.remove("Elevated");
		toMapIndex = -1;
		toMapName = "";
	} else if (name in mapTable[fromMapName][3]) {
		allMapsInBoard[toMapIndex].children[0].classList.remove("Elevated");
		toMapIndex = index;
		toMapName = name;
		allMapsInBoard[toMapIndex].children[0].classList.add("Elevated");
	}
}

async function MakeMove() {
	const result = (await fetch("MoveBattalion", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"from": fromMapName, "to": toMapName, "units": battalionsToMove})
	})).json();

	moveButton.style.display = "none";
	fromMapIndex = -1;
	fromMapName = "";
	battalionsToMove = 0;

	toMapIndex = -1;
	toMapName = "";

	
}

