let thisTeam = null;

let elementsBase = document.querySelector(".ItemHolders");
let elements = elementsBase.children;

let weaponsTree = {
	"standardIssue": {
		"name": "Standard Issue",
		"moneyCost": 0,
		"researchPointCost": 0,
		"unlocks": ["garretGreaser", "resupply"],
		"dependency": [],
		"position": 0,
		"unlocked": true
	},
	"garretGreaser": {
		"name": "M1 Garret/Greaser",
		"moneyCost": 0,
		"researchPointCost": 5,
		"unlocks": ["n357condor", "signalDmr", "dagger"],
		"dependency": ["standardIssue"],
		"position": 1,
		"unlocked": false
	},
	"resupply": {
		"name": "Resupply",
		"moneyCost": 0,
		"researchPointCost": 3,
		"unlocks": ["tacticalGrenade", "nvGoggles"],
		"dependency": ["standardIssue"],
		"position": 1,
		"unlocked": false
	},
	"dagger": {
		"name": "Dagger",
		"moneyCost": 20,
		"researchPointCost": 10,
		"unlocks": ["slamR"],
		"dependency": ["garretGreaser"],
		"position": 2,
		"unlocked": false
	},
	"signalDmr": {
		"name": "Signal DMR",
		"moneyCost": 50,
		"researchPointCost": 7,
		"unlocks": ["slamR", "slDefender", "patriot"],
		"dependency": ["garretGreaser"],
		"position": 2,
		"unlocked": false
	},
	"n357condor": {
		"name": ".357 Condor",
		"moneyCost": 20,
		"researchPointCost": 3,
		"unlocks": [],
		"dependency": ["garretGreaser"],
		"position": 2,
		"unlocked": false
	},
	"nvGoggles": {
		"name": "Night Vision",
        "moneyCost": 50,
        "researchPointCost": 3,
        "unlocks": ["suppressors"],
		"dependency": ["resupply"],
        "position": 2,
		"unlocked": false
    },
	"tacticalGrenade": {
		"name": "Tactical Grenades",
        "moneyCost": 20,
        "researchPointCost": 5,
        "unlocks": ["thumper"],
		"dependency": ["resupply"],
        "position": 2,
		"unlocked": false
    },
    "patriot": {
		"name": "Patriot",
        "moneyCost": 100,
        "researchPointCost": 15,
        "unlocks": ["patriotGl", "reconLrr"],
		"dependency": ["signalDmr"],
        "position": 3,
		"unlocked": false
    },
    "slDefender": {
		"name": "SL-Defender",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["reconLrr", "automatico"],
		"dependency": ["signalDmr"],
        "position": 3,
		"unlocked": false
    },
    "slamR": {
		"name": "Slam-R",
        "moneyCost": 50,
        "researchPointCost": 10,
        "unlocks": [],
		"dependency": ["signalDmr", "dagger"],
        "position": 3,
		"unlocked": false
    },
    "patriotGl": {
		"name": "Patriot GL",
        "moneyCost": 200,
        "researchPointCost": 10,
        "unlocks": [],
		"dependency": ["patriot", "thumper"],
        "position": 4,
		"unlocked": false
    },
	"reconLrr": {
		"name": "Recon LRR",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["scalpel"],
		"dependency": ["patriot", "slDefender"],
        "position": 4,
		"unlocked": false
    },
	"automatico": {
		"name": "Automatico",
        "moneyCost": 100,
        "researchPointCost": 7,
        "unlocks": [],
		"dependency": ["slDefender"],
        "position": 4,
		"unlocked": false
    },
	"scalpel": {
		"name": "Scalpel",
        "moneyCost": 200,
        "researchPointCost": 20,
        "unlocks": [],
		"dependency": ["reconLrr"],
        "position": 4,
		"unlocked": false
    },
    "thumper": {
		"name": "Thumper",
        "moneyCost": 100,
        "researchPointCost": 10,
        "unlocks": ["patriotGl"],
		"dependency": ["tacticalGrenade"],
        "position": 3,
		"unlocked": false
    },
	"suppressors": {
		"name": "Suppressors",
        "moneyCost": 20,
        "researchPointCost": 5,
        "unlocks": [],
		"dependency": ["nvGoggles"],
        "position": 3,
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

	if (weaponsTree[key]["unlocked"]) {
		element.children[1].children[2].style.display = "none";
		element.children[1].classList.add("Acquireable");

		if (reciprocate) weaponsTree[key]["unlocks"].forEach((item) => {
			ReRenderTreeItem(item);
		});

	} else {
		let isBuyable = true;
		for (const e of weaponsTree[key]["dependency"]) {
			if (!weaponsTree[e]["unlocked"]) {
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
	const baseHtml = "	<img src=\"Images/Weapons/\">\n" +
		"	<div class=\"Menu2\">\n" +
		"		<h3>$50 Money</h3>\n" +
		"		<h3>0 Research</h3>\n" +
		"		<button>Buy</button>\n" +
		"	</div>\n" +
		"	<h3>Standard Issue</h3>";

	let weaponsTreeKeys = Object.keys(weaponsTree);
	weaponsTreeKeys.forEach((weaponName) => {
		let element = document.querySelector('.ItemHolders #' + weaponName);

		element.innerHTML = baseHtml;
		element.children[0].src = `Images/Weapons/${weaponName}.webp`;
		element.children[2].innerHTML = weaponsTree[weaponName]["name"];

		element.children[1].children[0].innerHTML = `$${weaponsTree[weaponName]["moneyCost"]} Money`;
		element.children[1].children[1].innerHTML = `${weaponsTree[weaponName]["researchPointCost"]} Research`;

		ReRenderTreeItem(weaponName, element);

		element.children[1].children[2].addEventListener('click', (e) => {
			BuyWeapon(weaponName, element);
		});
	});
}

async function SyncTeamWeaponTreeView(render = true) {
	const result = await ((await fetch("../GetTeamWeaponTree", {
			method: "POST",
			headers: {"Content-type": "Application/json; charset=UTF-8"},
			body: JSON.stringify({"team": thisTeam})
		}
	)).json());

	result.forEach((key) => {
		if (key != "0") {
			weaponsTree[key]["unlocked"] = true;
			if (render) ReRenderTreeItem(key, null, true);
		}
	});
	console.log(weaponsTree);
}

async function BuyWeapon(name, element) {
	const result = await ((await fetch("../BuyWeapon", {
		method: "POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"weapon": name, "team": thisTeam})
	})).json());

	if (result["bought"] != true) return;

	await SyncTeamWeaponTreeView();
	window.parent.postMessage("SyncStatistics", "*");
}