globalFields = {
	time: "Afternoon",
	day: 0
}
ravenFields = {
	gold: 240,
	researchPoints: 8,
}
eagleFields = {
	gold: 240,
	researchPoints: 8,
}

currentTeam = 2

function GetCurrentTeam() {
	return currentTeam;
}
function SwitchTeam() {
	currentTeam = currentTeam == 1 ? 2 : 1;

}

function GetField(type, field) {
	switch (type) {
		case 0:
			return globalFields[field];
		case 1:
			return ravenFields[field];
		case 2:
			return eagleFields[field];
	}
}
function ModifyField(type, field, value) {
	switch (type) {
		case 0:
			globalFields[field] = value;
			break;
		case 1:
			ravenFields[field] = value;
			break;
		case 2:
			eagleFields[field] = value;
			break;
	}
}
function ModifyGold(team, value) {
	switch (team) {
		case 1:
			console.log(ravenFields["gold"]);
			ravenFields["gold"] = value;
			document.querySelector(".Dashboard-Statistics #Gold").innerHTML = "Gold: " + ravenFields["gold"];
			break;
		case 2:
			console.log(eagleFields["gold"]);
			eagleFields["gold"] = value;
			document.querySelector(".Dashboard-Statistics #Gold").innerHTML = "Gold: " + eagleFields["gold"];
			break;
	}
}