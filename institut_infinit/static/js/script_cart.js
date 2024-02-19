document.addEventListener('DOMContentLoaded', function ()
{
    let recommandationProdCheck = document.getElementById("recommandation");

    recommandationProdCheck.addEventListener("change", unlockEmployees);

    function unlockEmployees()
    {
        let selectEmployees = document.getElementById("employee_name");

        if (recommandationProdCheck.checked == true)
        {
            selectEmployees.disabled = false;
        }
        else
        {
            selectEmployees.value = "none";
            selectEmployees.disabled = true;
        }
    }
});