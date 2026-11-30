let thisTeam = null;

let elementsBase = document.querySelector(".ItemHolders");
let elements = elementsBase.children;

let vehiclesTree = {
	"groundTransport": {
		"name": "Ground Transport",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["rhino", "buzzard", "razorbackMg", "prowler"],
		"dependency": [],
		"position": 0,
		"unlocked": true
	},
	"mg": {
		"name": "MG Turret",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["razorbackMg", "antiTankTurret"],
		"dependency": [],
		"position": 0,
		"unlocked": true
	},
	"prowler": {
		"name": "Prowler",
		"moneyCost": 50,
		"researchPointCost": 5,
		"unlocks": ["mudskipper"],
		"dependency": ["groundTransport"],
		"position": 1,
		"unlocked": false
	},
	"mudskipper": {
		"name": "Mudskipper",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["prowler"],
		"position": 2,
		"unlocked": false
	},
	"rhino": {
		"name": "Rhino",
		"moneyCost": 50,
		"researchPointCost": 10,
		"unlocks": ["attackBoat", "cassowary"],
		"dependency": ["groundTransport"],
		"position": 1,
		"unlocked": false
	},
	"attackBoat": {
		"name": "Attack Boat",
		"moneyCost": 100,
		"researchPointCost": 10,
		"unlocks": [],
		"dependency": ["rhino"],
		"position": 2,
		"unlocked": false
	},
	"buzzard": {
		"name": "Buzzard",
		"moneyCost": 50,
		"researchPointCost": 10,
		"unlocks": ["cassowary", "blackbird"],
		"dependency": ["groundTransport"],
		"position": 1,
		"unlocked": false
	},
	"cassowary": {
		"name": "Cassowary",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["buzzard"],
		"position": 2,
		"unlocked": false
	},
	"blackbird": {
		"name": "Blackbird",
		"moneyCost": 100,
		"researchPointCost": 10,
		"unlocks": ["raptor"],
		"dependency": ["buzzard"],
		"position": 2,
		"unlocked": false
	},
	"raptor": {
		"name": "Raptor",
		"moneyCost": 100,
		"researchPointCost": 15,
		"unlocks": [],
		"dependency": ["blackbird"],
		"position": 3,
		"unlocked": false
	},
	"razorbackMg": {
		"name": "Razorback MG",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": [],
		"dependency": ["mg", "groundTransport"],
		"position": 1,
		"unlocked": false
	},
	"antiTankTurret": {
		"name": "Anti-Tank Turret",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": ["antiAirTurrent"],
		"dependency": ["mg"],
		"position": 1,
		"unlocked": false
	},
	"antiAirTurrent": {
		"name": "Anti-Air Turret",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": [],
		"dependency": ["antiTankTurret"],
		"position": 2,
		"unlocked": false
	}
}

RenderWeaponTreeViewInitial();
window.addEventListener("message", (event) => {
	data = event.data;

	if (data["type"] == "setTeam") {
		thisTeam = data["team"];
		if (thisTeam == "raven") SetRavenColourTheme();
		SyncTeamWeaponTreeView();
	}
	else if (data["type"] == "reload") SyncTeamWeaponTreeView();
});

function SetRavenColourTheme() {
	window.CSS.registerProperty({
		name: "--teamColour",
		syntax: "<color>",
		inherits: false,
		initialValue: "rgb(233, 64, 64)",
	});
	window.CSS.registerProperty({
		name: "--teamColour2",
		syntax: "<color>",
		inherits: false,
		initialValue: "rgb(238, 126, 126)",
	});
}
// SyncTeamWeaponTreeView(false);

function ReRenderTreeItem(key, element = null, reciprocate = false) {
	if (element == null) element = document.querySelector('.ItemHolders #' + key);

	if (vehiclesTree[key]["unlocked"]) {
		element.children[1].children[2].style.display = "none";
		element.children[1].classList.add("Acquireable");

		if (reciprocate) vehiclesTree[key]["unlocks"].forEach((item) => {
			ReRenderTreeItem(item);
		});

	} else {
		let isBuyable = true;
		for (const e of vehiclesTree[key]["dependency"]) {
			if (!vehiclesTree[e]["unlocked"]) {
				isBuyable = false;
				break;
			}
		}

		if (isBuyable) {
			element.children[1].children[2].style.display = "block";
			element.children[1].classList.add("Acquireable");
		} else {
			element.children[1].children[2].style.display = "none";
			element.children[1].classList.remove("Acquireable");
		}
	}
}
function RenderWeaponTreeViewInitial() {
	const baseHtml = "	<img src=\"Images/Vehicles/\">\n" +
		"	<div class=\"Menu2\">\n" +
		"		<h3>$50 Money</h3>\n" +
		"		<h3>0 Research</h3>\n" +
		"		<button>Buy</button>\n" +
		"	</div>\n" +
		"	<h3>Standard Issue</h3>";

	let weaponsTreeKeys = Object.keys(vehiclesTree);
	weaponsTreeKeys.forEach((weaponName) => {
		let element = document.querySelector('.ItemHolders #' + weaponName);

		element.innerHTML = baseHtml;
		element.children[0].src = `Images/Vehicles/${weaponName}.png`;
		element.children[2].innerHTML = vehiclesTree[weaponName]["name"];

		element.children[1].children[0].innerHTML = `$${vehiclesTree[weaponName]["moneyCost"]} Money`;
		element.children[1].children[1].innerHTML = `${vehiclesTree[weaponName]["researchPointCost"]} Research`;

		ReRenderTreeItem(weaponName, element);

		element.children[1].children[2].addEventListener('click', (e) => {
			BuyWeapon(weaponName, element);
		});
	});
}

async function SyncTeamWeaponTreeView(render = true) {
	const result = await ((await fetch("../GetTeamVehicleTree", {
			method: "POST",
			headers: {"Content-type": "Application/json; charset=UTF-8"},
			body: JSON.stringify({"team": thisTeam})
		}
	)).json());

	result.forEach((key) => {
		if (key != "0") {
			vehiclesTree[key]["unlocked"] = true;
			if (render) ReRenderTreeItem(key, null, true);
		}
	});
	console.log(vehiclesTree);
}

async function BuyWeapon(name, element) {
	const result = await ((await fetch("../BuyVehicle", {
		method: "POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"weapon": name, "team": thisTeam})
	})).json());

	if (result["bought"] != true) return;

	await SyncTeamWeaponTreeView();
	window.parent.postMessage("SyncStatistics", "*");
}