const statuSelect = document.getElementById("id_status");
const ratingWrapper = document.getElementById("rating_wrapper");

function toggleRating(){
    if (statuSelect.value === "3") {
        ratingWrapper.style.display = "block";
    } else {
        ratingWrapper.style.display = "none";
        document.getElementById("id_rating").value = ""
    }
}

toggleRating();
statuSelect.addEventListener("change", toggleRating);