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

function UpdateStatistics() {
	const response = fetch("RetrieveStatistics",
		{
			method: "POST",
			body: JSON.stringify({
				field: "money",
				team: "eagle",
			}),
			headers: {
				"Content-type": "application/json; charset=UTF-8"
			}
		}
	)
	response.json.then((data) => {
		print(data);
	});
}