
document.addEventListener("DOMContentLoaded", function ()
{
    let stars = document.getElementById("ratingStar").children;

    let starsArray = Array.from(stars);

    starsArray.forEach(function (star) {
        star.addEventListener("mouseover", function (event) {
            let starId = event.target.id;
            hoverStarEffect(starId);
        });
    });

    function hoverStarEffect(starId)
    {
        let ratingStar = document.getElementById("ratingStar");
        ratingStar.innerHTML = "";

        for (let i = 1; i <= 5; i++) {
            
            if (i <= starId)
            {
                ratingStar.insertAdjacentHTML("beforeend", "<i id='" + i + "' class='mx-1 bi bi-star-fill' style='color: var(--gold-light);'></i>")
            }
            else
            {
                ratingStar.insertAdjacentHTML("beforeend", "<i id='" + i + "' class='mx-1 bi bi-star' style='color: var(--gold-light);'></i>")
            }
            
        }

        let rating = document.getElementById("rating").value = starId

        stars = document.getElementById("ratingStar").children;

        starsArray = Array.from(stars);

        starsArray.forEach(function (star) {
            star.addEventListener("mouseover", function (event) {
                let starId = event.target.id;
                hoverStarEffect(starId);
            });
        });
    }

})