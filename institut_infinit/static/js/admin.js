// Ici on confirme si l'utilisateur veut vraiment se deconnecter
function confirmLogout() {
    var confirmation = confirm("Êtes-vous sûr de vouloir vous déconnecter?");

    if (confirmation) {
        window.location.href = "../logout/";
    }

    return false;
}

// Ici on confirme si l'admin veut vraiment apporter les moficiations
function confirmUpdateInfos() {
    var confirmation = confirm("Êtes-vous sûr de vouloir effectuer les modifications?");   
    if (confirmation) {
        alert("Les modifications ont été apportées");
        window.location.href = "../infos/";
    }

    return false;
}

// Ici on confirme si l'admin veut vraiment canceler les moficiations
function confirmCancelUpdateInfos() {
    var confirmation = confirm("Êtes-vous sûr de vouloir annuler les modifications?");

    if (confirmation) {
        alert("Les modifications ont été annulées");
        window.location.href = "../infos/";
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

// Recherche de produits dans la page admin/products
document.getElementById('productSearchBox').addEventListener('input', function () {
    let searchQuery = this.value.toLowerCase();
    let rows = document.querySelectorAll('#productTable tbody tr.product-row');

    rows.forEach(function (row) {
        let productName = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
        row.style.display = productName.includes(searchQuery) ? '' : 'none';
    });
});

// Recherche de giftcards dans la page admin/products
document.getElementById('giftcardSearchBox').addEventListener('input', function () {
    let searchQuery = this.value.toLowerCase();
    let rows = document.querySelectorAll('#giftcardTable tbody tr.giftcard-row');

    rows.forEach(function (row) {
        let giftcardCode = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
        row.style.display = giftcardCode.includes(searchQuery) ? '' : 'none';
    });
});

    