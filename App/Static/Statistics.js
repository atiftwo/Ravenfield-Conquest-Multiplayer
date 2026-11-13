function GetGold() {
	const response = fetch("GetStatistics",
		{
			method: "POST",
			body: JSON.stringify({
				fieldToGet: "gold"
			}),
			headers: {
				"Content-type": "application/json; charset=UTF-8"
			}
		}
	);
	response.json().then((data) => {
		print(data);
	});
}

function SetGold() {
	const response = fetch("SetStatistics",
		{
			method: "POST",
			body: JSON.stringify({
				fieldToGet: "gold",
				value: 200
			}),
			headers: {
				"Content-type": "application/json; charset=UTF-8"
			}
		}
	)
	response.json().then((data) => {
		print(data);
	});
}