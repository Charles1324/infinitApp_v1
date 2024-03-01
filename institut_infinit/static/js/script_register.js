document.getElementById("phone").addEventListener("keypress", function(event) {
    let phone = document.getElementById("phone");
    let numberEnter = phone.value.length;

    if(numberEnter == 12 && phone.value[0] !== "0")
    {
        phone.value = phone.value
        event.preventDefault();
    }
});

document.getElementById("phone").addEventListener("blur", function(){
    let phoneNumber = this.value

    phoneNumber = phoneNumber.replace(/\D/g, '');

    let phoneNumberFormatted = phoneNumber.replace(/(\d{3})(\d{3})(\d{4})/, "$1 $2-$3");

    this.value = phoneNumberFormatted
})

function validationTelEntrer (elementId){
    document.getElementById(elementId).addEventListener("beforeinput", function(event)
    {
        if(event.data != null)
        {
            if(!event.data.match(/^[0-9]*$/))
            {
                event.preventDefault();
            }
        }
    });
}

function validationCodePostalEntrer(elementId){
    document.getElementById(elementId).addEventListener("beforeinput", function(event){
        let codePostal = this.value;
    
        console.log(codePostal.length)
    
        if(codePostal.length % 2 === 0)
        {
            if(event.data != null)
            {
                if(!event.data.match(/^[A-Za-z\s\-]*$/))
                {
                    event.preventDefault();
                }
            }
        }
        else
        {
            if(event.data != null)
            {
                if(!event.data.match(/^[0-9]*$/))
                {
                    event.preventDefault();
                }
            }
        }
    })
}

document.getElementById("codePostal").addEventListener("blur", function(){
    let codePostal = this.value

    let codePostalFormatted = codePostal.replace(/^([a-zA-Z]\d[a-zA-Z])?(\d[a-zA-Z]\d)$/, "$1 $2");

    this.value = codePostalFormatted.toUpperCase();
})

document.getElementById("codePostal").addEventListener("keypress", function(event) {
    let codePostal = document.getElementById("codePostal");
    let charEnter = codePostal.value.length;

    if(charEnter == 6)
    {
        codePostal.value = codePostal.value
        event.preventDefault();
    }
});

validationCodePostalEntrer("codePostal")

validationTelEntrer("phone")


// Validation caractère entrer par l'utilisateur pour nom et prénom
validationInput("id_last_name");
validationInput("id_first_name");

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
        showError("danger", "Veuillez saisir votre prénom et nom complet!")
        lastName.style.border = "2px solid crimson";
        firstName.style.border = "2px solid crimson";

        return;
    }
    else
    {
        document.getElementById("errorRegisterDj").innerHTML = "";
        lastName.style.border = "2px solid green";
        firstName.style.border = "2px solid green";
    }

    if (email.value.trim() == "")
    {
        showError("danger", "Veuillez saisir une adresse courriel valide!")
        email.style.border = "2px solid crimson";

        return;
    }
    else
    {
        document.getElementById("errorRegisterDj").innerHTML = "";
        email.style.border = "2px solid green";
    }

    if (password.value.trim() == confirmPassword.value.trim() && password.value != "" && confirmPassword.value != "")
    {
        password.style.border = "2px solid green";
        confirmPassword.style.border = "2px solid green";

        document.getElementById("errorRegisterDj").innerHTML = "";
        
        document.getElementById("id_password").value = password.value;
    }
    else
    {
        password.style.border = "2px solid crimson";
        confirmPassword.style.border = "2px solid crimson";
    }

}

function showError(type, message){
    document.getElementById("errorRegisterDj").innerHTML = "";
    document.getElementById("errorRegisterDj").insertAdjacentHTML("afterbegin", "<div class='alert box-alert alert-" + type + " mb-0 d-flex align-items-center justify-content-between' role='alert'>"
    + "<div>"
    + "<strong>Message : </strong> " + message
    + "</div>"
    + "<button type='button' class='close btn btn-" + type + "' onclick='closeNotifRegister()'>"
    + "<span aria-hidden='true'>&times;</span>"
    + "</button>"
    + "</div>"
    );
}

function closeNotifRegister(){
    let errorDj = document.getElementById("errorRegisterDj");

    errorDj.innerHTML = ""
}

function showPassword(){
    let btn = document.getElementById("btnShowPassword");
    let showHide = btn.parentElement.parentElement.getElementsByClassName("form-control");
    
    if(btn.children[0].className == "fa-regular fa-eye")
    {
        btn.innerHTML = '<i class="fa-regular fa-eye-slash"></i>';
        showHide[0].attributes[0].nodeValue = "text";
    }
    else
    {
        btn.innerHTML = '<i class="fa-regular fa-eye"></i>';
        showHide[0].attributes[0].nodeValue = "password";
    }
    
}

