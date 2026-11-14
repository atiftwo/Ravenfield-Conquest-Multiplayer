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

thisTeam = "eagle"

function SetTeam(team) {
	thisTeam = team;
	document.querySelector(".DimmerBox").classList.add("Invisible");
}

async function UpdateStatistics() {
	const response = await fetch("RetrieveStatistics",
		{
			method: "POST",
			body: JSON.stringify({"team": thisTeam}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8",
				"Get-Current-Team-Statistics": true,
				"Get-General-Statistics": true
			}
		}
	);
	const result = await response.json();

	document.querySelector("#money").innerHTML = '$' + result["money"]
	document.querySelector("#researchPoints").innerHTML = result["researchPoints"]
	document.querySelector("#totalBattalions").innerHTML = result["battalionsCount"] + "/15"
}

async function MoveBattalion(from, to, units) {
	const response = await fetch("MoveBattalion",
		{
			method: "POST",
			body: JSON.stringify({
				"from": from,
				"to": to,
				"units": units
			}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8",
			}
		}
	)
	const result = await response.json()
	
}

function EndTurn() {
	const response = fetch("EndTurn",
		{
			method: "POST",
			body: JSON.stringify({"team": thisTeam}),
			headers: {
				"Content-type": "Application/json; charset=UTF-8",
				"Get-Current-Team-Statistics": true,
				"Get-General-Statistics": true
			}
		}
	);
	// const result = response.json();
	UpdateStatistics();
}