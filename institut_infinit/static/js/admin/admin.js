//ON LOAD
document.addEventListener('DOMContentLoaded', function () {
    let displayServicesTable = this.getElementById('displayservices');
    if (displayServicesTable){
        refreshManagementTable('services');
    }

    let displayProducstTable = this.getElementById('displayproducts');
    if (displayProducstTable){
        refreshManagementTable('products');
    }

    let displayProdCategoriesTable = this.getElementById('displayprodcategories');
    if (displayProdCategoriesTable){
        refreshManagementTable('prodcategories');
    }

    let displayProdServicesTable = this.getElementById('displayprodservices');
    if (displayProdServicesTable){
        refreshManagementTable('prodservices');
    }

    let displayServReviewsTable = this.getElementById('displayservreviews');
    if (displayServReviewsTable){
        refreshManagementTable('servreview');
    }

    let displayProdReviewsTable = this.getElementById('displayprodreviews');
    if (displayProdReviewsTable){
        refreshManagementTable('prodreviews');
    }

    let desplayTreatTable = this.getElementById('displaytreatments');
    if (desplayTreatTable){
        refreshManagementTable('treatments');
    }

    let displayTreatPlanTable = this.getElementById('displaytreatplan');
    if (displayTreatPlanTable){
        refreshManagementTable('treatplan');
    }

    let displayTreatOptTable = this.getElementById('displaytreatopt');
    if (displayTreatOptTable){
        refreshManagementTable('treatopt');
    }

    let displayHomeImgTable = this.getElementById('displayhomeimg');
    if (displayHomeImgTable){
        refreshManagementTable('homeimg');
    }

    let displayOnlineOrdersExpeditionTable = this.getElementById('displayonlineordersexpedition');
    if (displayOnlineOrdersExpeditionTable){
        refreshManagementTable('onlineordersexpedition');
    }
    
    let displayOnlineOrdersRamassageTable = this.getElementById('displayonlineordersramassage');
    if (displayOnlineOrdersRamassageTable){
        refreshManagementTable('onlineordersramassage');
    }
    let displayServAchievementsTable = this.getElementById('displayservachievementsimg');
    if (displayServAchievementsTable){
        refreshManagementTable('achievementimg');
    }

    let displaySuppliersTable = this.getElementById('displaysuppliers');
    if (displaySuppliersTable){
        refreshManagementTable('suppliers');
    }
    
    
    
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

    // Confirmation modal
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

});

function cacherSection(section) {
    let titre = document.getElementById('titre-pageproduit');
    
    let productssection = document.getElementById('products-section');
    let categoriessection = document.getElementById('categories-section');
    let servicessection = document.getElementById('services-section');

    let btnshowproducts = document.getElementById('btn-showproducts')
    let btnshowcategories = document.getElementById('btn-showcategories')
    let btnshowservices = document.getElementById('btn-showservices')

    if (section == 'products-section'){
        titre.textContent = 'Les produits';
        if (productssection.classList.contains('hidden')){
            productssection.classList.remove('hidden');
            categoriessection.classList.add('hidden');
            servicessection.classList.add('hidden');
            btnshowproducts.classList.add('border-success','text-decoration-underline');
            btnshowcategories.classList.remove('border-success','text-decoration-underline');
            btnshowservices.classList.remove('border-success','text-decoration-underline');
        }
    }
    if (section == 'categories-section'){
        titre.textContent = 'Les catégories';
        if (categoriessection.classList.contains('hidden')){
            categoriessection.classList.remove('hidden');
            servicessection.classList.add('hidden');
            productssection.classList.add('hidden');
            btnshowcategories.classList.add('border-success','text-decoration-underline');
            btnshowproducts.classList.remove('border-success','text-decoration-underline');
            btnshowservices.classList.remove('border-success','text-decoration-underline');      
        }
    }
    if (section == 'services-section'){
        titre.textContent = 'Les services';
        if (servicessection.classList.contains('hidden')){
            servicessection.classList.remove('hidden');
            categoriessection.classList.add('hidden');
            productssection.classList.add('hidden');
            btnshowservices.classList.add('border-success','text-decoration-underline');
            btnshowproducts.classList.remove('border-success','text-decoration-underline');
            btnshowcategories.classList.remove('border-success','text-decoration-underline');
        }
    }
}

function showPin(){
    let btn = document.getElementById("btnShowPin");
    let pininput = btn.parentElement.parentElement.querySelector("input[name='info_pin']");
    let iconshowpin = document.getElementById("iconshowpin");
    
    if (iconshowpin.classList.contains('bi-eye','text-success')){
        pininput.type = "text"
        iconshowpin.classList.remove('bi-eye','text-success');
        iconshowpin.classList.add('bi-eye-slash','text-danger');
    }else{
        pininput.type = "password"
        iconshowpin.classList.remove('bi-eye-slash','text-danger');
        iconshowpin.classList.add('bi-eye','text-success');
    }

}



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
        let rows = document.querySelectorAll('#product-list tbody tr.producttable-row');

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
            }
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
        var productRows = document.querySelectorAll('.producttable-row');
        let inputProduct = document.getElementById('productSearchBox');
        inputProduct.value = '';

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
var fileInputImgAcceuil = document.getElementById('fileinput_img_path');
var fileInputImgAchiev = document.getElementById('fileinput_achiev_image');

var formInfoImgMenu = document.getElementById('id_info_img_menu');
var formInfoImgFavicon = document.getElementById('id_info_img_favicon');
var formInfoImgRapport = document.getElementById('id_info_img_rapport');
var formImgProduct = document.getElementById('id_prod_image');
var formImgPromo = document.getElementById('id_promo_picture');
var formImgAcceuil = document.getElementById('id_img_path');
var formImgAchiev = document.getElementById('id_achiev_image');

if (fileInputImgAchiev) {
    fileInputImgAchiev.addEventListener('change', function () {
        updateFormFields(fileInputImgAchiev, formImgAchiev);
    });
}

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

if (fileInputImgAcceuil) {
    fileInputImgAcceuil.addEventListener('change', function () {
        updateFormFields(fileInputImgAcceuil, formImgAcceuil);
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
                        "<li id='service-{{ promotion.promo_id }}' class='list-group-item bg-dark text-white'>" +
                            "<div class='d-flex row list-row-smallsize'>" +
                                "<p class='col-md-6'>Nom du service</p>" +    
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
                                     + "<i class='bi bi-eye-slash text-black'></i></a>" + service.serv_name + "</li>";
                        } else if (!serviceIsHomepage && count >= 6) {
                            var temp = "<li id=" + service.serv_id + " class='list-group-item'>" + service.serv_name + "</li>";
                        } else {
                            var temp = "<li id=" + service.serv_id + " class='list-group-item'><a href=" + urlToggleServiceVisibility + " title='Afficher dans accueil' data-toggle='tooltip' class='float-end togglebtn-service' onclick='refreshManagementTable(\"services\");'>"
                                     + "<i class='bi bi-eye text-black'></i></a>" + service.serv_name + "</li>";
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
                        var num_products_on_homepage = response.num_products_on_homepage;
                        var product = response.products[key];
                        var rowClass;

                        var switchHideProducts = document.getElementById('switchHideProducts');
                        if (switchHideProducts.checked) {
                            rowClass = (product.prod_visible === 0) ? 'table-danger hidden' : 'table-success';
                        }else{
                            rowClass = (product.prod_visible === 0) ? 'table-danger' : 'table-success';
                        }
                        var visibilityIcon = (product.prod_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (product.prod_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleProductVisibility = "/admin/products/toggle_prod_visibility/" + product.prod_id +"/"


                        var urlToggleProductVisibilityHomepage = "/admin/products/toggle_prod_visibility_home/" + product.prod_id +"/"

                        var urlProductEdit = "/admin/products/edit/" + product.prod_id +"/"

                        if (product.prod_visible === 1){
                            var showVisToast = "ShowToast(\"Produit retiré!\", \"" + product.prod_name + " est maintenant non-disponible\", \"bg-danger\",\"" + product.prod_id + "\",\"" + product.prod_name + "\");'>"
                        }else{
                            var showVisToast = "ShowToast(\"Produit ajouté!\", \"" + product.prod_name + " est maintenant disponible\", \"bg-success\",\"" + product.prod_id + "\",\"" + product.prod_name + "\");'>"
                        }

                        if (product.prod_homepage === 1 ) {
                            var visibilityHomeIcon = '<i class="bi bi-house-dash text-danger"></i>';
                            var visibilityHomeTitle = 'Cacher de la page d\'acceuil';
                            var showVisHomeToast = "ShowToast(\"Produit retiré!\", \"" + product.prod_name + " est maintenant enlevé de votre acceuil\", \"bg-danger\",\"" + product.prod_id + "\",\"" + product.prod_name + "\");'>"
                        }else{
                            if (num_products_on_homepage < 10){
                                var visibilityHomeIcon = '<i class="bi bi-house-add text-success"></i>';
                                var visibilityHomeTitle = 'Afficher sur la page d\'acceuil';
                                var showVisHomeToast = "ShowToast(\"Produit ajouté!\", \"" + product.prod_name + " est maintenant visible sur votre acceuil\", \"bg-success\",\"" + product.prod_id + "\",\"" + product.prod_name + "\");'>"
                            }else{
                                var visibilityHomeIcon = '';
                                var visibilityHomeTitle = '';
                                var showVisHomeToast = "'>"
                            }
                        }
                        
                        
                            var row = "<tr class='" + rowClass + " align-middle producttable-row'>" +
                                "<th scope='row' hidden>" + product.prod_id + "</th>" +
                                "<td><img src='/" + product.prod_image + "' alt='NoImage' class='list-image'></td>" +
                                "<td title='" + product.prod_name + "' data-toggle='tooltip' class='table-overflow-field'>" + product.prod_name + "</td>" +
                                "<td>" + product.fk_category__cat_name + "</td>" +
                                "<td>" + product.fk_company__sup_companyname + "</td>" +
                                "<td title='" + product.prod_description + "' data-toggle='tooltip' class='table-overflow-field'>" + product.prod_description + "</td>" +
                                "<td>" + product.prod_price.toFixed(2) + "$</td>" +
                                "<td>" + product.prod_stock + "</td>" +
                                "<td class='text-center'>" +
                                "<div class='d-flex'>" +
                                    "<div class='col-action'>" +
                                        "<a href='" + urlToggleProductVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                        "onclick='refreshManagementTable(\"products\");" + showVisToast + visibilityIcon + "</a>" +
                                    "</div>" +
                                    "<div class='col-action'>" +
                                        "<a href='" + urlProductEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                    "</div>" +
                                    "<div class='col-action'>" + 
                                        "<a href='" + urlToggleProductVisibilityHomepage + "' title='" + visibilityHomeTitle + "' data-toggle='tooltip'" +
                                        "onclick='refreshManagementTable(\"products\");" + showVisHomeToast + visibilityHomeIcon + "</a>" +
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

    if (area === "prodcategories") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayprodcategories").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayprodcategories tbody").empty(); 
                    for (var key in response.prodcategory) {
                        var prodcategory = response.prodcategory[key];
                        var rowClass = (prodcategory.cat_visible === 0) ? 'table-danger' : 'table-success';

                        var visibilityIcon = (prodcategory.cat_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (prodcategory.cat_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleCategoryVisibility = "/admin/category/toggle_category_visibility/" + prodcategory.category_id +"/"

                        var urlCategoryEdit = "/admin/category/edit/" + prodcategory.category_id +"/"   
                        
                        if (prodcategory.cat_visible === 1) 
                            var showVisToast = "ShowToast(\"Categorie retiré!\", \"" + prodcategory.cat_name + " est maintenant non-disponible\", \"bg-danger\",\"" + prodcategory.category_id + "\",\"" + prodcategory.cat_name + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Categorie ajouté!\", \"" + prodcategory.cat_name + " est maintenant disponible\", \"bg-success\",\"" + prodcategory.category_id + "\",\"" + prodcategory.cat_name + "\");'>"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + prodcategory.category_id + "</th>" +
                            "<td title='" + prodcategory.cat_name + "' data-toggle='tooltip' class='table-overflow-field'>" + prodcategory.cat_name + "</td>" +
                            "<td title='" + prodcategory.cat_desc + "' data-toggle='tooltip' class='table-overflow-field'>" + prodcategory.cat_desc + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlToggleCategoryVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                    "onclick='refreshManagementTable(\"prodcategories\");" + showVisToast + visibilityIcon + "</a>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlCategoryEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayprodcategories tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }

    if (area === "prodservices") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayprodservices").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayprodservices tbody").empty(); 
                    for (var key in response.services) {
                        var prodservice = response.services[key];
                        var rowClass = (prodservice.serv_visible === 0) ? 'table-danger' : 'table-success';

                        var visibilityIcon = (prodservice.serv_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (prodservice.serv_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleProdServiceVisibility = "/admin/services/toggle_serv_visibility/" + prodservice.serv_id +"/"

                        var urlProdServiceEdit = "/admin/services/edit/" + prodservice.serv_id +"/"   
                        
                        if (prodservice.serv_visible === 1) 
                            var showVisToast = "ShowToast(\"Service retiré!\", \"" + prodservice.serv_name + " est maintenant non-disponible\", \"bg-danger\",\"" + prodservice.serv_id + "\",\"" + prodservice.serv_name + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Service ajouté!\", \"" + prodservice.serv_name + " est maintenant disponible\", \"bg-success\",\"" + prodservice.serv_id + "\",\"" + prodservice.serv_name + "\");'>"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + prodservice.category_id + "</th>" +
                            "<td title='" + prodservice.serv_name + "' data-toggle='tooltip' class='table-overflow-field'>" + prodservice.serv_name + "</td>" +
                            "<td title='" + prodservice.serv_description + "' data-toggle='tooltip' class='table-overflow-field'>" + prodservice.serv_description + "</td>" +
                            "<td>" + prodservice.serv_price.toFixed(2) + "$</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlToggleProdServiceVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                    "onclick='refreshManagementTable(\"prodservices\");" + showVisToast + visibilityIcon + "</a>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlProdServiceEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayprodservices tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }

    
    if (area === "servreview") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayservreviews").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayservreviews tbody").empty(); 
                    for (var key in response.reviews) {
                        var servreview = response.reviews[key];

                        var rowClass;
                        if (servreview.review_visible === null) {
                            rowClass = 'table-danger';
                        } else {
                            rowClass = 'table-success';
                        }


                        var visibilityIcon = (servreview.review_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (servreview.review_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleServReviewVisibility = "/admin/services/toggle_servreview_visibility/" + servreview.review_id +"/"
                
                        if (servreview.review_visible === 1) 
                            var showVisToast = "ShowToast(\"Review retiré!\", \"" + servreview.review_id + " est maintenant non-visible\", \"bg-danger\",\"" + servreview.review_id + "\",\"" + servreview.review_id + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Review ajouté!\", \"" + servreview.review_id + " est maintenant visible\", \"bg-success\",\"" + servreview.review_id + "\",\"" + servreview.review_id + "\");'>"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + servreview.review_id + "</th>" +
                            "<td>" + servreview.review_date.replace('T', ' ') + "</td>" +
                            "<td>" + servreview.fk_service__serv_name + "</td>" +
                            "<td>" + servreview.review_rating + "</td>" +
                            "<td title='" + servreview.review_message + "' data-toggle='toggletip' class='table-overflow-field'>" + servreview.review_message + "</td>" +
                            "<td title='" + servreview.fk_user__first_name + "' data-toggle='toggletip' class='table-overflow-field'>" + servreview.fk_user__first_name + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlToggleServReviewVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                    "onclick='refreshManagementTable(\"servreview\");" + showVisToast + visibilityIcon + "</a>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayservreviews tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }

    if (area === "prodreviews") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayprodreviews").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayprodreviews tbody").empty(); 
                    for (var key in response.reviews) {
                        var prodreview = response.reviews[key];

                        var rowClass;
                        if (prodreview.review_visible === null) {
                            rowClass = 'table-danger';
                        } else {
                            rowClass = 'table-success';
                        }


                        var visibilityIcon = (prodreview.review_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (prodreview.review_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleProdReviewVisibility = "/admin/products/toggle_prodreview_visibility/" + prodreview.review_id +"/"
                
                        if (prodreview.review_visible === 1) 
                            var showVisToast = "ShowToast(\"Review retiré!\", \"" + prodreview.review_id + " est maintenant non-visible\", \"bg-danger\",\"" + prodreview.review_id + "\",\"" + prodreview.review_id + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Review ajouté!\", \"" + prodreview.review_id + " est maintenant visible\", \"bg-success\",\"" + prodreview.review_id + "\",\"" + prodreview.review_id + "\");'>"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + prodreview.review_id + "</th>" +
                            "<td>" + prodreview.review_date.replace('T', ' ') + "</td>" +
                            "<td>" + prodreview.fk_product__prod_name + "</td>" +
                            "<td>" + prodreview.review_rating + "</td>" +
                            "<td title='" + prodreview.review_message + "' data-toggle='toggletip' class='table-overflow-field'>" + prodreview.review_message + "</td>" +
                            "<td title='" + prodreview.fk_user__first_name + "' data-toggle='toggletip' class='table-overflow-field'>" + prodreview.fk_user__first_name + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlToggleProdReviewVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                    "onclick='refreshManagementTable(\"prodreviews\");" + showVisToast + visibilityIcon + "</a>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayprodreviews tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }


    if (area === "treatments") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displaytreatments").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displaytreatments tbody").empty(); 
                    for (var key in response.treatments) {
                        var treatment = response.treatments[key];

                        var rowClass;
                        if (treatment.treat_visibility === null) {
                            rowClass = 'table-danger';
                        } else {
                            rowClass = 'table-success';
                        }


                        var visibilityIcon = (treatment.treat_visibibility === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (treatment.treat_visibibility === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        var urlToggleTreatVisibility = "/admin/treatments/toggle_treatment_visibility/" + treatment.treat_id +"/"

                        urlProdServiceEdit = "/admin/treatments/edit/" + treatment.treat_id +"/" 
                
                        if (treatment.treat_visibibility === 1) 
                            var showVisToast = "ShowToast(\"Review retiré!\", \"" + treatment.treat_id + " est maintenant non-disponible\", \"bg-danger\",\"" + treatment.treat_id + "\",\"" + treatment.treat_id + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Review ajouté!\", \"" + treatment.treat_id + " est maintenant disponible\", \"bg-success\",\"" + treatment.treat_id + "\",\"" + treatment.treat_id + "\");'>"
        
                        var row = "<tr class='" + rowClass + " align-middle product-row'>" +
                            "<th scope='row' hidden>" + treatment.treat_id + "</th>" +
                            "<td>" + treatment.treat_name + "</td>" +
                            "<td title='" + treatment.treat_description + "' data-toggle='toggletip' class='table-overflow-field'>" + treatment.treat_description + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                    "<a href='" + urlToggleTreatVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                    "onclick='refreshManagementTable(\"treatments\");" + showVisToast + visibilityIcon + "</a>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                "<a href='" + urlProdServiceEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displaytreatments tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }


    if (area === "treatopt") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displaytreatopt").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displaytreatopt tbody").empty(); 
                    for (var key in response.treatmentopts) {
                        var treatmentopt = response.treatmentopts[key];
                        var trashIcon = '<i class="bi bi-trash3 text-danger"></i>' 
                        var urlOptRemove = "/admin/treatments/permanent_remove_treatopt/" + treatmentopt.treatopt_id + "/"
                        var showVisToast = "ShowToast(\"Option éffacé!\", \"" + treatmentopt.treatopt_name + " est maintenant éffacé!\", \"bg-danger\",\"" + treatmentopt.treatopt_id + "\",\"" + treatmentopt.treatopt_id + "\");'>"

                        if (treatmentopt.treatopt_description === null){
                            treatmentopt.treatopt_description = "";
                        }

                        var row = "<tr class='table-success align-middle product-row'>" +
                            "<th scope='row' hidden>" + treatmentopt.treatopt_id + "</th>" +
                            "<td title='" + treatmentopt.treatopt_name + "' data-toggle='toggletip' class='table-overflow-field'>" + treatmentopt.treatopt_name + "</td>" +
                            "<td title='" + treatmentopt.treatopt_description + "' data-toggle='toggletip' class='table-overflow-field'>" + treatmentopt.treatopt_description + "</td>" +
                            "<td class='text-center'>" +
                            "<div class='d-flex'>" +
                                "<div class='col-action'>" +
                                "</div>" +
                                "<div class='col-action'>" +
                                "</div>" +
                                "<div class='col-action'>" + 
                                "<a href='" + urlOptRemove + "' onclick='refreshManagementTable(\"treatopt\");" + showVisToast + trashIcon + "</a>" +
                                "</div>" +
                            "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displaytreatopt tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }
    
    if (area === "treatplan") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displaytreatplan").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displaytreatplan tbody").empty(); 
                    for (var key in response.treatmentplans) {
                        var treatmentplan = response.treatmentplans[key];
                        var trashIcon = '<i class="bi bi-trash3 text-danger"></i>' 
                        var urlTreatPlanRemove = "/admin/treatments/permanent_remove_treatmentplan/" + treatmentplan.treatplan_id + "/"
                        var showVisToast = "ShowToast(\"Plan éffacé!\", \"" + treatmentplan.treatplan_name + " est maintenant éffacé!\", \"bg-danger\",\"" + treatmentplan.treatplan_id + "\",\"" + treatmentplan.treatplan_id + "\");'>"
    
                        urlTreatPlanEdit = "/admin/treatmentsplans/edit/" + treatmentplan.treatplan_id +"/" 
    
                        var row = "<tr class='align-middle product-row text-white'>" +
                            "<th scope='row'>" + treatmentplan.treatplan_id + "</th>" +
                            "<td title='" + treatmentplan.treatplan_name + "' data-toggle='toggletip' class='table-overflow-field'>" + treatmentplan.treatplan_name + "</td>" +
                            "<td title='" + treatmentplan.treatplan_description + "' data-toggle='toggletip' class='table-overflow-field'>" + treatmentplan.treatplan_description + "</td>" +
                            "<td class='text-center'>" + treatmentplan.treatplan_efficacity + "</td>" +
                            "<td class='text-center'>" + treatmentplan.treatplan_price.toFixed(2) + "$</td>" +
                            "<td class='text-center'>" +
                                "<div class='d-flex'>" +
                                    "<div class='col-action'>" +
                                    "</div>" +
                                    "<div class='col-action'>" +
                                    "<a href='" + urlTreatPlanEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                    "</div>" +
                                    "<div class='col-action'>" + 
                                    "<a href='" + urlTreatPlanRemove + "' title='Supprimer' data-toggle='tooltip' onclick='refreshManagementTable(\"treatplan\");" + showVisToast + trashIcon + "</a>" +
                                    "</div>" +
                                "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displaytreatplan tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }
    
    if (area === "achievementimg"){
        var count = 0
        setTimeout(function() {
            var url = $("#displayservachievementsimg").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayservachievementsimg").empty();               
                    for (var key in response.achievements) {
                        var achievements = response.achievements[key];
                        var trashIcon = '<i class="bi bi-trash3 text-danger"></i>'
                        var showToast = "ShowToast(\"Image éffacé!\", \"Image #" + achievements.id + " est maintenant éffacé!\", \"bg-danger\",\"" + achievements.id + "\",\"" + achievements.id + "\");'>"
                        var permanent_remove_achievimg = "/admin/services/permanent_remove_achievimg/" + achievements.id + "/"
                        temp= "<div class='card col-md-3 bg-dark m-1'>" +
                                "<img class='card-img-top col-md-3 emp-preview-image mt-3' src='/" + achievements.achiev_image + "' alt='Card image cap'>" +
                                "<div class='d-flex justify-content-center card-body'>" +
                                    "<a href='" + permanent_remove_achievimg + "' class='text-danger text-decoration-none' title='Supprimer cette image?' data-toggle='tooltip' onclick='refreshManagementTable(\"achievementimg\");" + showToast + trashIcon + "</a>" +
                                "</div>" +
                            "</div>";
                        $("#displayservachievementsimg").append(temp);
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300); 
    }


    if (area === "homeimg"){
        var count = 0
        setTimeout(function() {
            var url = $("#displayhomeimg").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayhomeimg").empty();               
                    for (var key in response.homeimgs) {
                        var homeimgs = response.homeimgs[key];
                        var trashIcon = '<i class="bi bi-trash3 text-danger h2"></i>'
                        var showToast = "ShowToast(\"Image éffacé!\", \"Image #" + homeimgs.img_id + " est maintenant éffacé!\", \"bg-danger\",\"" + homeimgs.img_id + "\",\"" + homeimgs.img_id + "\");'>"
                        var permanent_remove_homeimg = "/admin/sitemanagement/perm_removehomeimg/" + homeimgs.img_id + "/"
                        temp= "<div class='card col-md-3 bg-dark m-1'>" +
                                "<img class='card-img-top col-md-3 emp-preview-image mt-3' src='/" + homeimgs.img_path + "' alt='Card image cap'>" +
                                "<div class='d-flex justify-content-center card-body'>" +
                                    "<a href='" + permanent_remove_homeimg + "' class='text-danger text-decoration-none' title='Supprimer cette image?' data-toggle='tooltip' onclick='refreshManagementTable(\"homeimg\");" + showToast +  trashIcon + "</a>" +
                                "</div>" +
                            "</div>";
                        $("#displayhomeimg").append(temp);
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300); 
    }

    if (area === "onlineordersexpedition") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayonlineordersexpedition").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayonlineordersexpedition tbody").empty(); 
                    for (var key in response.onlineorders) {
                        var onlineorders = response.onlineorders[key];
                        var invoiceDate = new Date(onlineorders.invoice_date);
                        var formattedDate = invoiceDate.toLocaleDateString('en-US', {
                            year: 'numeric',
                            month: '2-digit',
                            day: '2-digit',
                            hour: '2-digit',
                            minute: '2-digit',
                            hour12: false
                          })
                          

                        urlViewInvoice = "/admin/invoices/view/" + onlineorders.invoice_id +"/" 
    
                        var row = "<tr class='user-row align-middle bg-white table-warning'>" +
                            "<th scope='row' hidden>" + onlineorders.invoice_id + "</th>" +
                            "<td>" + formattedDate.replace('24:00', '00:00') + "</td>" +
                            "<td>" + onlineorders.invoice_status + "</td>" +
                            "<td>" + onlineorders.fk_user__first_name + " " + onlineorders.fk_user__last_name + "</td>" +
                            "<td title='" + onlineorders.invoice_delivery_address + "' data-toggle='toggletip' class='table-overflow-field'>" + onlineorders.invoice_delivery_address + "</td>" +
                            "<td class='text-center'>" + onlineorders.invoice_total.toFixed(2) + "$</td>" +
                            "<td class='text-center'>" +
                                "<div class='d-flex'>" +
                                    "<div class='col-action'>" +
                                    "</div>" +
                                    "<div class='col-action'>" +
                                    "<a href='" + urlViewInvoice + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                    "</div>" +
                                    "<div class='col-action'>" + 
                                    "<a href='#' title='Completé la commande # " + onlineorders.invoice_id + "?' data-toggle='tooltip' data-bs-toggle='modal' data-bs-target='#confirmationModal'" +
                                    "data-id='" + onlineorders.invoice_id + "' data-name='commande # " + onlineorders.invoice_id + "'data-delete-url='/admin/invoices/update/" + onlineorders.invoice_id + "/true/'" +
                                    "data-bgcolor='bg-success' data-description=' est maintenant completé!' onclick='refreshManagementTable(\"onlineordersexpedition\")'><i class='bi bi-send text-success'></i></a>" +
                                    "</div>" +
                                "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayonlineordersexpedition tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 1000);       
    }

    if (area === "onlineordersramassage") {
        var count = 0;
        setTimeout(function() {
            var url = $("#displayonlineordersramassage").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displayonlineordersramassage tbody").empty(); 
                    for (var key in response.onlineorders) {
                        var onlineorders = response.onlineorders[key];
                        var invoiceDate = new Date(onlineorders.invoice_date);
                        var formattedDate = invoiceDate.toLocaleDateString('en-US', {
                            year: 'numeric',
                            month: '2-digit',
                            day: '2-digit',
                            hour: '2-digit',
                            minute: '2-digit',
                            hour12: false
                          })
                          

                        urlViewInvoice = "/admin/invoices/view/" + onlineorders.invoice_id +"/" 
    
                        var row = "<tr class='user-row align-middle bg-white table-warning'>" +
                            "<th scope='row' hidden>" + onlineorders.invoice_id + "</th>" +
                            "<td>" + formattedDate.replace('24:00', '00:00') + "</td>" +
                            "<td>" + onlineorders.invoice_status + "</td>" +
                            "<td>" + onlineorders.fk_user__first_name + " " + onlineorders.fk_user__last_name + "</td>" +
                            "<td>" + onlineorders.invoice_total.toFixed(2) + "$</td>" +
                            "<td class='text-center'>" +
                                "<div class='d-flex'>" +
                                    "<div class='col-action'>" +
                                    "</div>" +
                                    "<div class='col-action'>" +
                                    "<a href='" + urlViewInvoice + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                    "</div>" +
                                    "<div class='col-action'>" + 
                                    "<a href='#' title='Completé la commande # " + onlineorders.invoice_id + "?' data-toggle='tooltip' data-bs-toggle='modal' data-bs-target='#confirmationModal'" +
                                    "data-id='" + onlineorders.invoice_id + "' data-name='commande # " + onlineorders.invoice_id + "'data-delete-url='/admin/invoices/update/" + onlineorders.invoice_id + "/false/'" +
                                    "data-bgcolor='bg-success' data-description=' est maintenant completé!' onclick='refreshManagementTable(\"onlineordersramassage\")'><i class='bi bi-send text-success'></i></a>" +
                                    "</div>" +
                                "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displayonlineordersramassage tbody").append(row);
                        count++;
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 1000);       
    }

    if (area === "suppliers"){
        var count = 0;
        setTimeout(function() {
            var url = $("#displaysuppliers").data("get-url");
            $.ajax({
                type: 'GET',
                url: url,
                success: function(response) {
                    $("#displaysuppliers tbody").empty(); 
                    for (var key in response.suppliers) {
                        var suppliers = response.suppliers[key];

                        rowClass = (suppliers.sup_visible === 1) ? 'table-success' : 'table-danger';

                        var visibilityIcon = (suppliers.sup_visible === 1) ? '<i class="bi bi-eye-slash text-black"></i>' : '<i class="bi bi-eye text-black"></i>';
                        var visibilityTitle = (suppliers.sup_visible === 1) ? 'Cacher sur le site web' : 'Afficher sur le site web';
                        if (suppliers.sup_visible === 1) 
                            var showVisToast = "ShowToast(\"Fournisseur retiré!\", \"" + suppliers.sup_companyname + " est maintenant non-disponible\", \"bg-danger\",\"" + suppliers.sup_id + "\",\"" + suppliers.sup_companyname + "\");'>"
                        else
                            var showVisToast = "ShowToast(\"Fournisseur ajouté!\", \"" + suppliers.sup_companyname + " est maintenant disponible\", \"bg-success\",\"" + suppliers.sup_id + "\",\"" + suppliers.sup_companyname + "\");'>"
                        var urlToggleSupplierVisibility = "/admin/suppliers/toggle_supplier_visibility/" + suppliers.sup_id +"/"
                        var urlSupplierPlanEdit = "/admin/suppliers/edit/" + suppliers.sup_id +"/" 
                        
                        if (suppliers.sup_id != 9595){
                        var row = "<tr class='" + rowClass + " align-middle product-row text-black'>" +
                            "<th scope='row' hidden>" + suppliers.sup_id + "</th>" +
                            "<td title='" + suppliers.sup_companyname + "' data-toggle='toggletip' class='table-overflow-field'>" + suppliers.sup_companyname + "</td>" +
                            "<td>" + suppliers.nbr_products + "</td>" +
                            "<td>" + suppliers.sup_contactname + "</td>" +
                            "<td>" + suppliers.sup_website + "</td>" +
                            "<td>" + suppliers.sup_phone + "</td>" +
                            "<td>" + suppliers.sup_email + "</td>" +
                            "<td class='text-center'>" +
                                "<div class='d-flex'>" +
                                    "<div class='col-action'>" +
                                        "<a href='" + urlToggleSupplierVisibility + "' title='" + visibilityTitle + "' data-toggle='tooltip'" +
                                        "onclick='refreshManagementTable(\"suppliers\");" + showVisToast + visibilityIcon + "</a>" +
                                    "</div>" +
                                    "<div class='col-action'>" +
                                        "<a href='" + urlSupplierPlanEdit + "' title='Éditer' data-toggle='tooltip'><i class='bi bi-pencil text-blue'></i></a>" +
                                    "</div>" +
                                    "<div class='col-action'>" + 
                                    "</div>" +
                                "</div>" +
                            "</td>" +
                            "</tr>";     
                        $("#displaysuppliers tbody").append(row);
                        count++;
                        }            
                    }
                },
                error: function(xhr, status, error) {
                    console.error("Ajax request error:", xhr, status, error);
                }
            });
        }, 300);       
    }
    

}
