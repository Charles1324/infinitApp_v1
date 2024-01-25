$(document).ready(function(){

// Aller chercher le token CSRF
function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}




// Ici on confirme si l'admin veut vraiment apporter les modifications
function AskUserConfirmation(action) {
    var confirmation = confirm("Êtes-vous sûr de vouloir " + action + "?");   
    if (confirmation) {

        // Logout
         if (action == "vous déconnecter"){
            var logoutUrl = document.getElementById('logout').getAttribute('data-logout-url');
            window.location.href = logoutUrl;
            return true
         }

        return true;
    } else {
        alert("Annulées");
        return false;
    }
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


// Invoices.html
// Recherche de factures dans la page admin/invoices
var invoiceSearchBox = document.getElementById('invoiceSearchBox');
if (invoiceSearchBox) {
    invoiceSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#invoiceTable tbody tr.invoice-row');

        rows.forEach(function (row) {
            let invoiceId = row.querySelector('th').textContent.toLowerCase();
            let userName = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
            let empName = row.querySelector('td:nth-child(13)').textContent.toLowerCase();
            let match = invoiceId.includes(searchQuery) || userName.includes(searchQuery) || empName.includes(searchQuery);
            row.style.display = match ? '' : 'none';
        });
    });
}

// products.php
// Recherche de produits dans la page admin/products
var productSearchBox = document.getElementById('productSearchBox');
if (productSearchBox) {
    productSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#productTable tbody tr.product-row');

        rows.forEach(function (row) {
            let productName = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
            row.style.display = productName.includes(searchQuery) ? '' : 'none';
        });
    });
}

// Recherche de giftcards dans la page admin/products
var giftcardSearchBox = document.getElementById('giftcardSearchBox');
if (giftcardSearchBox) {
    giftcardSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#giftcardTable tbody tr.giftcard-row');

        rows.forEach(function (row) {
            let giftcardCode = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
            row.style.display = giftcardCode.includes(searchQuery) ? '' : 'none';
        });
    });
}



});