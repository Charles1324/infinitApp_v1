//ON LOAD
// Confirmation modal
document.addEventListener('DOMContentLoaded', function () {
    var dataId, dataName, modalDescription, dataBgColor, dataTitle;
    $('#confirmationModal').on('show.bs.modal', function (event) {
        var button = $(event.relatedTarget);
        dataId = button.data('id');
        dataName = button.data('name');
        dataTitle = button.attr('title');
        dataBgColor = button.data('bgcolor');
        modalDescription = button.data('description');
        var deleteUrl = button.data('delete-url');

        var modal = $(this);
        modal.find('.modal-body').text('Etes-vous sûr de vouloir ' + dataTitle.toLowerCase());
        modal.find('.modal-footer #confirmLink').attr('href', deleteUrl);
        modal.find('#confirmLink').removeClass('bg-success bg-danger bg-info bg-warning bg-primary bg-secondary').addClass(dataBgColor);
    });

    $('#confirmationModal #confirmLink').on('click', function () {
        $('#confirmationModal').removeClass('show');
        $('.modal-backdrop').remove();
        ShowToast(
            "Action effectuer!", 
            dataName + modalDescription, 
            dataBgColor,
            dataId,
            dataName
        );
    });

    var displayservices = document.getElementById('displayservices');
    if (displayservices) {
        refreshManagementTable('services'); 
    }
    var displayproducts = document.getElementById('displayproducts');
    if (displayproducts) {
        refreshManagementTable('products'); 
    }

});


//Function de confirmation d'impression de facture
function showPrintConfirmation() {
    var confirmPrint = window.confirm("Voulez-vous imprimer cette facture?");
    if (confirmPrint) {
        window.addEventListener('afterprint', function() {
            window.close();  
        });

        window.print();
    } else {
        window.close(); 
    }
}

//Reports.html
// Declaration de variable pour date pre-etabli
var currentDate = new Date();
var oneMonthAgo = new Date(currentDate)
oneMonthAgo.setMonth(currentDate.getMonth() - 1)

//On met la date par defaut a aujourd'hui
var reportSaleStartDateInput = document.getElementById('salestart_date');
var reportSaleEndtDateInput = document.getElementById('saleend_date');
var reportCatStartDateInput = document.getElementById('catstart_date');
var reportCatEndtDateInput = document.getElementById('catend_date');

if (reportSaleStartDateInput && reportSaleEndtDateInput) {
    reportSaleStartDateInput.valueAsDate = currentDate;
    reportSaleEndtDateInput.valueAsDate = currentDate;
}
if (reportCatStartDateInput && reportCatEndtDateInput) {
    reportCatStartDateInput.valueAsDate = oneMonthAgo;
    reportCatEndtDateInput.valueAsDate = currentDate;
}


//Cest la switch qui sert a cacher ou afficher les factures "Annulé"
var switchHideInvoices = document.getElementById('switchHideInvoices');
if (switchHideInvoices) {
    invoicesRowVisibility();
}

//Cest la switch qui sert a cacher ou afficher les utilisateurs "supprimer"
var switchHideUsers = document.getElementById('switchHideUsers');
if (switchHideUsers) {
    usersRowVisibility();
}

//Cest la switch qui sert a cacher les giftcards vide
var switchHideGiftcards = document.getElementById('switchHideGiftcards');
if (switchHideGiftcards) {
    giftcardsRowVisibility();
}

//Cest la switch qui sert a cacher ou afficher les produits "supprimer"
var switchHideProducts = document.getElementById('switchHideProducts');
if (switchHideProducts) {
    productsRowVisibility();
}



// Ici on confirme si l'admin veut vraiment apporter les modifications
function AskUserConfirmation(action) {
    var confirmation = confirm("Êtes-vous sûr de vouloir " + action);   
    if (confirmation) {

        // Logout
         if (action == "vous déconnecter?"){
            var logoutUrl = document.getElementById('logout').getAttribute('data-logout-url');
            window.location.href = logoutUrl;
            return true
         }
        return true;
    } else {
        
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
        let searchQuery = this.value.trim().toLowerCase();
        let rows = document.querySelectorAll('#invoiceTable tbody tr');

        rows.forEach(function (row) {
            let invoiceId = row.querySelector('th').textContent.trim().toLowerCase();
            let userName = row.querySelector('td:nth-child(2)').textContent.trim().toLowerCase();
            let empName = row.querySelector('td:nth-child(13)').textContent.trim().toLowerCase();
            let match = invoiceId.includes(searchQuery) || userName.includes(searchQuery) || empName.includes(searchQuery);
            row.style.display = match ? '' : 'none';
        });
    });
}

// Products.html
// Recherche de produits dans la page admin/products
var productSearchBox = document.getElementById('productSearchBox');
if (productSearchBox) {
    productSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#product-list tbody tr.product-row');

        rows.forEach(function (row) {
            let productName = row.querySelector('td:nth-child(3)').textContent.toLowerCase();
            let productCategory = row.querySelector('td:nth-child(4)').textContent.trim().toLowerCase();
            let productSupplier = row.querySelector('td:nth-child(5)').textContent.trim().toLowerCase();
            let match = productName.includes(searchQuery) || productCategory.includes(searchQuery) || productSupplier.includes(searchQuery);
            row.style.display = match ? '' : 'none';
        });
    });
}

// Giftcards.html
// Recherche de giftcards dans la page admin/giftcards
var giftcardSearchBox = document.getElementById('giftcardSearchBox');
if (giftcardSearchBox) {
    giftcardSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#giftcard-list tbody tr.align-middle');

        rows.forEach(function (row) {
            let giftcardCode = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
            row.style.display = giftcardCode.includes(searchQuery) ? '' : 'none';
        });
    });
}

// users.html
// Recherche d'utilisateurs dans la page admin/accounts
var usersSearchBox = document.getElementById('usersSearchBox');
if (usersSearchBox) {
    usersSearchBox.addEventListener('input', function () {
        let searchQuery = this.value.toLowerCase();
        let rows = document.querySelectorAll('#user-list tbody tr.align-middle');

        rows.forEach(function (row) {
            let uname = row.querySelector('td:nth-child(2)').textContent.toLowerCase();
            let ucourriel = row.querySelector('td:nth-child(3)').textContent.toLowerCase();
            let uphone = row.querySelector('td:nth-child(4)').textContent.toLowerCase();
            let match = uname.includes(searchQuery) || ucourriel.includes(searchQuery) || uphone.includes(searchQuery);
            row.style.display = match ? '' : 'none';
            if(match == ""){
                switchHideUsers.disabled = true;
                switchHideUsers.checked = false;
            }else{
                switchHideUsers.disabled = false;
                switchHideUsers.checked = false;
            };
        });
    });
}

//Functions qui change le style des lignes dans les tables
function usersRowVisibility() {
    var switchHideUsers = document.getElementById('switchHideUsers'); 
    updateRowsVisibility();

    //Si la switch change
    switchHideUsers.addEventListener('change', function () {
        updateRowsVisibility();
    });

    //Function qui cache ou affiche la ligne
    function updateRowsVisibility() {
        var userRows = document.querySelectorAll('.user-row');

        userRows.forEach(function (row) {
            row.style.display = switchHideUsers.checked && row.classList.contains('table-danger') ? 'none' : 'table-row';
        });
    }
}


function productsRowVisibility() {
    var switchHideProducts = document.getElementById('switchHideProducts'); 
    updateRowsVisibility();

    //Si la switch change
    switchHideProducts.addEventListener('change', function () {
        updateRowsVisibility();
    });

    //Function qui cache ou affiche la ligne
    function updateRowsVisibility() {
        var productRows = document.querySelectorAll('.product-row');

        productRows.forEach(function (row) {
            row.style.display = switchHideProducts.checked && row.classList.contains('table-danger') ? 'none' : 'table-row';
        });
    }
}


function invoicesRowVisibility() {
    var switchHideInvoices = document.getElementById('switchHideInvoices'); 
    updateRowsVisibility();

    //Si la switch change
    switchHideInvoices.addEventListener('change', function () {
        updateRowsVisibility();
    });

    //Function qui cache ou affiche la ligne
    function updateRowsVisibility() {
        var invoiceRows = document.querySelectorAll('.invoices-row');

        invoiceRows.forEach(function (row) {
            row.style.display = switchHideInvoices.checked && row.classList.contains('table-danger') ? 'none' : 'table-row';
        });
    }
}


function giftcardsRowVisibility() {
    var switchHideGiftcards = document.getElementById('switchHideGiftcards'); 
    updateRowsVisibility();

    //Si la switch change
    switchHideGiftcards.addEventListener('change', function () {
        updateRowsVisibility();
    });

    //Function qui cache ou affiche la ligne
    function updateRowsVisibility() {
        var giftcardRows = document.querySelectorAll('.giftcards-row');

        giftcardRows.forEach(function (row) {
            row.style.display = switchHideGiftcards.checked && row.classList.contains('table-danger') ? 'none' : 'table-row';
        });
    }
}




//Lors d'une selection de photo dans le edit-employee on va aller mettre le name de l'image dans le input image
var userIdElement = document.getElementById('user-id');
if (userIdElement) {
    var userId = userIdElement.dataset.userId; // Receives the user.id

    var clickableImages = document.querySelectorAll('.clickable-image');
    var formPicture = document.querySelector('.form-floating input[name="picture"]');

    clickableImages.forEach(function (image) {
        image.addEventListener('click', function () {
            var imageName = this.getAttribute('name');
            formPicture.value = imageName;
            ShowToast("Nouvelle image", "Une nouvelle image a été sélectionnée, n'oubliez pas de sauvegarder", "bg-success");
        });
    });
}





// Toast
function ShowToast(customHeader, customBody, headerClass) {
    const header = customHeader;
    const body = customBody;

    const toastLive = document.getElementById('liveToast');
    const toastHeader = toastLive.querySelector('.toast-header strong');
    const toastHeaderContainer = toastLive.querySelector('.toast-header');
    const toastBody = toastLive.querySelector('.toast-body');

    toastHeader.textContent = header;
    toastHeaderContainer.className = 'toast-header ' + headerClass; 
    toastBody.textContent = body;

    const toastBootstrap = new bootstrap.Toast(toastLive);
    toastBootstrap.show();
}



// Ici on transfer le nom du fichier et son extension dans le input cacher, sinon il devient a null par defaut et on perds les anciennes infos
function updateFormFields(fileInput, formField) {
    var infoImgValue = fileInput.value.replace(/^.*[\\\/]/, '');
    formField.value = infoImgValue;
}

var fileInputImgMenu = document.getElementById('fileinput_info_img_menu');
var fileInputImgFavicon = document.getElementById('fileinput_info_img_favicon');
var fileInputImgRapport = document.getElementById('fileinput_info_img_rapport');
var fileInputImgProduct = document.getElementById('fileinput_prod_image');
var fileInputImgPromo = document.getElementById('fileinput_promo_picture');
var fileInputImgService = document.getElementById('fileinput_serv_image');

var formInfoImgMenu = document.getElementById('id_info_img_menu');
var formInfoImgFavicon = document.getElementById('id_info_img_favicon');
var formInfoImgRapport = document.getElementById('id_info_img_rapport');
var formImgProduct = document.getElementById('id_prod_image');
var formImgPromo = document.getElementById('id_promo_picture');
var formImgService = document.getElementById('id_serv_image');

if (fileInputImgMenu) {
    fileInputImgMenu.addEventListener('change', function () {
        updateFormFields(fileInputImgMenu, formInfoImgMenu);
    });
}

if (fileInputImgFavicon) {
    fileInputImgFavicon.addEventListener('change', function () {
        updateFormFields(fileInputImgFavicon, formInfoImgFavicon);
    });
}

if (fileInputImgRapport) {
    fileInputImgRapport.addEventListener('change', function () {
        updateFormFields(fileInputImgRapport, formInfoImgRapport);
    });
}

if (fileInputImgProduct) {
    fileInputImgProduct.addEventListener('change', function () {
        updateFormFields(fileInputImgProduct, formImgProduct);
    });
}

if (fileInputImgPromo) {
    fileInputImgPromo.addEventListener('change', function () {
        updateFormFields(fileInputImgPromo, formImgPromo);
    });
}

if (fileInputImgService) {
    fileInputImgService.addEventListener('change', function () {
        updateFormFields(fileInputImgService, formImgService);
    });
}


//Sitemanagement
function refreshManagementTable(area) {
    if (area === "services"){
        var count = 0
        setTimeout(function() {
            var url = $("#displayservices").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayservices").empty();
                    var temp = "<li class='list-group-item text-center bg-dark' id='displayServiceTableHeader'></li>";
                    $("#displayservices").append(temp);
                    var temp =
                        "<li id='promotion-{{ promotion.promo_id }}' class='list-group-item bg-dark text-white'>" +
                            "<div class='d-flex row list-row-smallsize'>" +
                                "<p class='col-md-6'>Nom du service</p>" +
                                "<p class='col-md-3'></p>" +
                                "<p class='col-md-3'></p>"  +  
                            "</div>" +
                        "</li>"
                    $("#displayservices").append(temp);
                    for (var key in response.services) {
                        if (response.services[key].serv_homepage === 1) {
                            count++;
                        }
                    }                   
                    for (var key in response.services) {
                        var service = response.services[key];
                        var urlToggleServiceVisibility = "/admin/sitemanagement/toggle_service_visibility_homepage/" + service.serv_id + "/";
                        var serviceIsHomepage = (service.serv_homepage !== null);

                        if (serviceIsHomepage) {
                            var temp = "<li id=" + service.serv_id + " class='list-group-item bg-success'><a href=" + urlToggleServiceVisibility + " title='Retirer de accueil' data-toggle='tooltip' class='float-end togglebtn-service' onclick='refreshManagementTable(\"services\");'>"
                                     + "<i class='bi bi-eye-slash text-black'></i></a>" + response.services[key].serv_name + "</li>";
                        } else if (!serviceIsHomepage && count >= 6) {
                            var temp = "<li id=" + service.serv_id + " class='list-group-item'>" + response.services[key].serv_name + "</li>";
                        } else {
                            var temp = "<li id=" + service.serv_id + " class='list-group-item'><a href=" + urlToggleServiceVisibility + " title='Afficher dans accueil' data-toggle='tooltip' class='float-end togglebtn-service' onclick='refreshManagementTable(\"services\");'>"
                                     + "<i class='bi bi-eye text-black'></i></a>" + response.services[key].serv_name + "</li>";
                        }

                        $("#displayservices").append(temp);
                        $("#displayServiceTableHeader").addClass("text-white").text("Services visible " + count + " / 6");
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300); 
    }


    if (area === "products") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayproducts").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayproducts tbody").empty(); 
                    for (var key in response.products) {
                        var product = response.products[key];
                        var rowClass = (product.prod_visible === 0) ? 'table-danger' : 'table-success';
                        var visibilityIcon = (product.prod_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (product.prod_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlPermanentProductRemove = "/admin/products/perm_remove/" + product.prod_id +"/"
                        var urlToggleProductVisibility = "/admin/products/toggle_prod_visibility/" + product.prod_id +"/"
                        var urlToggleProductEdit = "/admin/edit/" + product.prod_id +"/"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + product.prod_id + "</th>" +
                            "<td><img src='/" + product.prod_image + "' alt='NoImage' class='list-image'></td>" +
                            "<td title='" + product.prod_name + "' data-toggle='tooltip' class='table-overflow-field'>" + product.prod_name + "</td>" +
                            "<td>" + product.fk_category + "</td>" +
                            "<td>" + product.fk_company + "</td>" +
                            "<td title='" + product.prod_description + "' data-toggle='tooltip' class='table-overflow-field'>" + product.prod_description + "</td>" +
                            "<td>" + product.prod_price.toFixed(2) + "$</td>" +
                            "<td>" + product.prod_stock + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                            "<div class='col-action'>" +
                            "<a href='" + urlToggleProductVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip' onclick='refreshManagementTable(\"products\");'>" +
                            visibilityIcon + "</a>" +
                            "</div>" +
                            "<div class='col-action'>" +
                            "<a href='" + urlToggleProductEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                            "</div>" +
                            "<div class='col-action'>" +
                            "<a href='#' title='Éffacer " + product.prod_name + " des produits?' data-toggle='tooltip' data-bs-toggle='modal' data-bs-target='#confirmationModal' " +
                            "data-id='" + product.prod_id + "' data-name='" + product.prod_name + "' data-delete-url='" + urlPermanentProductRemove + "' data-bgcolor='bg-danger' " +
                            "data-description=' est maintenant éffacé!'><i class='bi bi-trash3 text-black'></i></a>" +
                            "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";
        
                        $("#displayproducts tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }

            });
        }, 300);       
    }
    


}