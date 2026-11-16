// GUI Elements
initialJoinMenu = document.querySelector(".DimmerBox");

teamIndicator = document.querySelector("#thisTeam");

money = document.querySelector("#money");
researchPoints = document.querySelector("#researchPoints");
totalBattalions = document.querySelector("#totalBattalions");

endTurnButton = document.querySelector("#endTurnBtn");

battleboardMaps = {
	"eagleCitadel": document.querySelector(".Battleboard#eagleCitadel")
}

turnIndicator = document.querySelector("#turnIndicator");

timeIndicator = document.querySelector("#timeIndicator");
dayCounter = document.querySelector("#dayCounter");

// Global variables and settings
thisTeam = "eagle";

document.domain = "127.0.0.1";
document.querySelector(".Battleboard").children[0].domain = "127.0.0.1";
// document.querySelector(".Battleboard").children[0].onload = function() {
// 	document.querySelector(".Battleboard").children[0].contentDocument.body.prepend("Battleboard.html");
// };

function InitClientSettings(teamName) {
	thisTeam = teamName;
	teamIndicator.innerHTML = (teamName == "eagle") ? "Eagle" : "Raven";

	UpdateTeamStatistics();
	UpdateGeneralStatistics();

	IsItMyTurn();

	initialJoinMenu.style.display = "none";
}
async function IsItMyTurn() {
	const response = await fetch("GetCurrentTeam",
		{
			method: "POST",
			body: JSON.stringify({}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8"
			}
		}
	);
	const result = await response.json();
	if (result["team"] == thisTeam) {
		turnIndicator.innerHTML = (result["team"] == "eagle") ? "Eagle's turn" : "Raven's turn";
		endTurnButton.style.display = "block";
	} else {
		turnIndicator.innerHTML = (result["team"] == "eagle") ? "Eagle's turn" : "Raven's turn";
		endTurnButton.style.display = "none";
	}
}
// setInterval(IsItMyTurn, 2000);

function EndTurn() {
	const response = fetch("EndTurn",
		{
			method: "POST",
			body: JSON.stringify({"team": thisTeam}),
			headers: {"Content-type": "Application/json; charset=UTF-8"}
		}
	);

	UpdateTeamStatistics();
	UpdateGeneralStatistics();

	endTurnButton.style.display = "none";
}

async function UpdateTeamStatistics() {
	const response = await fetch("RetrieveStatistics",
		{
			method: "POST",
			body: JSON.stringify({"team": thisTeam}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8",
				"Get-Team-Statistics": true
				// "Get-General-Statistics": true
			}
		}
	);
	const result = await response.json();

	money.innerHTML = '$' + result["money"];
	researchPoints.innerHTML = result["researchPoints"];
	totalBattalions.innerHTML = result["totalBattalions"] + "/" + result["maxBattalions"];
}
async function UpdateGeneralStatistics() {
	const response = await fetch("RetrieveStatistics",
		{
			method: "POST",
			body: JSON.stringify({"team": thisTeam}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8",
				// "Get-Team-Statistics": true
				"Get-General-Statistics": true
			}
		}
	);
	const result = await response.json();

	timeIndicator.innerHTML = result["time"];
	dayCounter.innerHTML = "Day " + result["day"];
}

// function GetGold() {
// 	const response = fetch("RetrieveStatistics",
// 		{
// 			method: "POST",
// 			body: JSON.stringify({
// 				fieldToGet: "gold"
// 			}),
// 			headers: {
// 				"Content-type": "application/json; charset=UTF-8"
// 			}
// 		}
// 	);
// 	response.json().then((data) => {
// 		print(data);
// 	});
// }
