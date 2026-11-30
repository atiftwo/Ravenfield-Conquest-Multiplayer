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

	purchaseButton.style.display = "none";
	moveButton.style.display = "none";
	endTurnButton.style.display = "none";
	if (lastOpenedMenu != null) lastOpenedMenu.style.display = "none";

	SyncStatistics();
	SyncMapTableFully();
}

window.addEventListener('message', (event) => {
	if (event.data == "SyncStatistics") SyncStatistics();
});