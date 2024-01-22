// Ici on confirme si l'utilisateur veut vraiment se deconnecter
function confirmLogout() {
    var confirmation = confirm("Êtes-vous sûr de vouloir vous déconnecter?");
    
    if (confirmation) {
        window.location.href = "../logout/";
    }

    return false;
}

// Ici on valide la connexion
function validationConnexion() {
    var id = document.log_form.username.value;
    var ps = document.log_form.password.value;

    if (id.length == "" && ps.length == "") {
        alert("Les champs nom d'utilisateur et mot de passe ne peuvent pas être vides");
        document.getElementById("username").classList.add("border", "border-danger");
        document.getElementById("password").classList.add("border", "border-danger");
        return false;
    } else {
        if (id.length == "") {
            alert("Le champs nom d'utilisateur ne peut pas être vide");
            document.getElementById("username").classList.add("border", "border-danger");
            return false;          
        }
        if (ps.length == "") {
            alert("Le champs mot de passe ne peut pas être vide");
            document.getElementById("password").classList.add("border", "border-danger");
            return false;
        }
        
        document.log_form.submit();
    }
}

    