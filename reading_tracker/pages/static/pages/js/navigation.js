const accountButton = document.getElementById("accountButton");
const accountBox = document.getElementById("accountBox");

accountButton.addEventListener("click", function (event) {
event.stopPropagation();
if (accountBox.style.display === "block") {
    accountBox.style.display = "none";
} else {
    accountBox.style.display = "block";
}
});

document.addEventListener("click", function (event) {
if (accountBox.style.display == "block" && !accountBox.contains(event.target)) {
    accountBox.style.display="none";
}
});