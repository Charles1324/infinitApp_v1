
// Validation caractère entrer par l'utilisateur pour nom et prénom
validationInput("id_last_name")
validationInput("id_first_name")

function validationInput (elementId){
    document.getElementById(elementId).addEventListener("beforeinput", function(event)
    {
        if(event.data != null)
        {
            if(!event.data.match(/^[A-Za-z\s\-]*$/))
            {
                event.preventDefault();
            }
        }
    });
}

// Validation Email & password entrer
function validationForm(){
    let lastName = document.getElementById("lname");
    let firstName = document.getElementById("fname");
    let email = document.getElementById("email");
    let password = document.getElementById("pass1");
    let confirmPassword = document.getElementById("pass2");

    
    if (lastName.value.trim() == "" || firstName.value.trim() == "")
    {
        document.getElementById("error").innerHTML = "";
        document.getElementById("error").insertAdjacentHTML("afterbegin", "<div class='alert alert-danger d-flex align-items-center justify-content-between' role='alert'>"
        + "<div>"
        + "<strong>Message : </strong> Veuillez saisir un nom complet!"
        + "</div>"
        + "<button type='button' class='close btn btn-danger' onclick='closeNotifRegister()'>"
        + "<span aria-hidden='true'>&times;</span>"
        + "</button>"
        + "</div>");
        lastName.style.border = "2px solid crimson";
        firstName.style.border = "2px solid crimson";

        return;
    }
    else
    {
        document.getElementById("error").innerHTML = "";
        lastName.style.border = "2px solid green";
        firstName.style.border = "2px solid green";
    }

    if (email.value.trim() == "")
    {
        document.getElementById("error").innerHTML = "";
        document.getElementById("error").insertAdjacentHTML("afterbegin", "<div class='alert alert-danger d-flex align-items-center justify-content-between' role='alert'>"
        + "<div>"
        + "<strong>Message : </strong> Veuillez saisir une adresse courriel valide!"
        + "</div>"
        + "<button type='button' class='close btn btn-danger' onclick='closeNotifRegister()'>"
        + "<span aria-hidden='true'>&times;</span>"
        + "</button>"
        + "</div>"
        );
        email.style.border = "2px solid crimson";

        return;
    }
    else
    {
        document.getElementById("error").innerHTML = "";
        email.style.border = "2px solid green";
    }

    if (password.value.trim() == confirmPassword.value.trim())
    {
        password.style.border = "2px solid green";
        confirmPassword.style.border = "2px solid green";

        document.getElementById("error").innerHTML = "";
        
        document.getElementById("id_password").value = password.value;
    }

}

function closeNotifRegister(){
    let errorDj = document.getElementById("errorRegisterDj");

    errorDj.innerHTML = ""
}