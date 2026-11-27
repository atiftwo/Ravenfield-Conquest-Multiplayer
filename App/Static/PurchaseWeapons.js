myPics.addEventListener("mousedown", (e) => {
  x = e.offsetX;
  y = e.offsetY;
  isDrawing = true;
});

myPics.addEventListener("mousemove", (e) => {
  if (isDrawing) {
    drawLine(context, x, y, e.offsetX, e.offsetY);
    x = e.offsetX;
    y = e.offsetY;
  }
});

window.addEventListener("mouseup", (e) => {
  if (isDrawing) {
    drawLine(context, x, y, e.offsetX, e.offsetY);
    x = 0;
    y = 0;
    isDrawing = false;
  }
});

let elements = document.querySelector(".ItemHolders").children;

async function BuyWeapon(name, index) {
	const result = await fetch("BuyWeapon", {
		method: "POST",
		headers: {"Content-type": "Application/json; charset=UTF-8"},
		body: JSON.stringify({"weapon": name, "team": window.parent.thisTeam})
	});

	if (result["bought"] != true) return;

	elements[index].classList.add("Disabled");
	elements[index].removeEventListener("click");

	await window.parent.SyncStatistics();
}