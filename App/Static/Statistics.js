async function SyncStatistics() {
	const result = (await (await fetch("GetTeamStatistics/" + thisTeam, {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json());
	
	money.innerHTML = '$' + result["money"];
	researchPoints.innerHTML = result["researchPoints"];
	totalBattalions.innerHTML = result["totalBattalions"] + '/' + result["maxBattalions"];

	turnIndicator.innerHTML = result["currentTeamInTurn"] + "'s turn";
	timeIndicator.innerHTML = result["currentTime"];
	dayCounter.innerHTML = "Day " + result["dayCounter"];
}
async function EndTurn() {
	await fetch("EndTurn", {
		method:"POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"team": thisTeam})
	});

	lockControls = true;

	moveButton.style.display = "none";
	endTurnButton.style.display = "none";

	SyncStatistics();
	SyncMapTableFully();
}