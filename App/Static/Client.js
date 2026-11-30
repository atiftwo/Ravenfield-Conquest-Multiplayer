// Global variables and settings
let thisTeam = "none";
let currentTeamInTurn = "none2";
let lockControls = false;

// GUI Elements
let initialJoinMenu = document.querySelector(".GameSetup").parentElement;
let battleStatusMenu = document.querySelector(".BattleStatus").parentElement.parentElement;

let teamIndicator = document.querySelector("#teamIndicator");

let money = document.querySelector("#money");
let researchPoints = document.querySelector("#researchPoints");
let totalBattalions = document.querySelector("#totalBattalions");

let purchaseButton = document.querySelector(".PurchaseButton");
let endTurnButton = document.querySelector("#endTurnBtn");

let turnIndicator = document.querySelector("#turnIndicator");

let timeIndicator = document.querySelector("#timeIndicator");
let dayCounter = document.querySelector("#dayCounter");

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

	teamIndicator.classList.add("Raven");
}
async function SyncCurrentTeamInTurn() {
	const result = (await (await fetch("GetCurrentTeam", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	})).json())["team"];

	if (currentTeamInTurn == result)
		return;

	currentTeamInTurn = result;
	turnIndicator.innerHTML = (currentTeamInTurn == "eagle") ? "Eagle's turn" : "Raven's turn";
	SyncMapTableFully();
	SyncStatistics()

	if (currentTeamInTurn == thisTeam) {
		lockControls = false;
		endTurnButton.style.display = "block";
		purchaseButton.style.display = "block";
	} else {
		lockControls = true;
		endTurnButton.style.display = "none";
		purchaseButton.style.display = "none";
	}
}

function InitClientSettings(teamName) {
	thisTeam = teamName;

	if (teamName == "raven") {
		teamIndicator.innerHTML = "Raven";

		SetRavenColourTheme();
	}
	initialJoinMenu.style.display = "none";

	document.querySelectorAll("iframe").forEach((e) => {
		e.contentWindow.postMessage({"type": "setTeam", "team": thisTeam}, "*");
	});

	SyncMapTableFully();
	SyncCurrentTeamInTurn();
	SyncStatistics();
}

SetActionMenu();
setInterval((e) => {if (lockControls) {SyncCurrentTeamInTurn(); SyncMapTableChanges();}}, 1000);
SyncMapTableFully();

function Save() {
	fetch("Save", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	});
}
async function Load() {
	await fetch("Load", {
		method:"GET",
		headers: {"Content-type": "Application/json; charset=UTF-8"}
	});


	document.querySelectorAll("iframe").forEach((e) => {
		e.contentWindow.postMessage({"type": "reload"}, "*");
	});

	InitClientSettings(thisTeam);
}