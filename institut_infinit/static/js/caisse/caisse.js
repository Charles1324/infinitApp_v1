function resetPage() {
    location.reload();
}

function returnToAdmin() {
    window.location.href = '/admin/homepage';
}

function checkPin() {
    var pin = document.getElementById('pinInput').value;
    if(pin == "1234") { // Remplacez "1234" par votre PIN
      $('#pinlockModal').modal('hide');
    } else {
      alert("PIN incorrect");
    }
  }

$('.autocomplete-customer').autocomplete({
    source: function (request, response) {
        $.getJSON("/caisse/search_customer/", { term: request.term }, function (data) {
            response(data);
        });
    },

    minLength: 3,
    select: function (event, ui) {   

        $("#id_search_customer").val(ui.item.label);
        $('#id_first_name').val(ui.item.first_name);
        $('#id_last_name').val(ui.item.last_name);
        $('#id_email').val(ui.item.email);
        $('#id_phone').val(ui.item.phone);
        $('#id_total_credits').val(ui.item.total_credits).text(ui.item.total_credits);
        $('#id_selected_customer_id').val(ui.item.selected_customer_id);       
        
        return false;
    }
});



$(document).ready(function () {
    $('#anonymousCustomerCheck').change(function () {
        if (this.checked) {
            $('#client-form input, #client-form button, #id_search_customer').not('#anonymousCustomerCheck').attr('disabled', true);
            
            $.ajax({
                url: '/caisse/set_anonymous_customer/',
                type: 'GET',
                success: function (data) {
                    $('#id_first_name').val(data.first_name);
                    $('#id_last_name').val(data.last_name);
                    $('#id_email').val(data.email);
                    $('#id_phone').val(data.phone);
                  
                    $('#id_selected_customer_id').val(data.selected_customer_id);
                },
                error: function (xhr, errmsg, err) {
                    alert(xhr.responseJSON.error || 'Erreur lors de la récupération du client anonyme.');
                }
            });

            
 
        } else {
            $('#client-form input, #client-form button').attr('disabled', false);
            $('#id_search_customer').attr('disabled', false);
            $('#client-form').find('input[type=text], input[type=number]').val('');
        }
    });
    $('.check-balance-btn').click(function (e) {
        e.preventDefault();

        var giftcardCode = $('#giftcard-code-input').val();
        var csrfToken = $('[name="csrfmiddlewaretoken"]').val();

        $.ajax({
            url: '/caisse/check_giftcard_balance/',
            type: 'POST',
            data: {
                'giftcard_code': giftcardCode,
                'csrfmiddlewaretoken': csrfToken
            },
            success: function (response) {

                $('#giftcard-balance-display').val('$' + response.balance.toFixed(2)) ;
                $('#use-giftcard-btn').prop('disabled', false);
                $('check-balance-btn').prop('disabled', true);
            },
            error: function (xhr, errmsg, err) {

                alert(xhr.responseJSON.error || 'Erreur lors de la vérification du solde.');
            }
        });
    });
});

$(document).ready(function() {
    $('#use-giftcard-btn').click(function() {
        var giftBalance = parseFloat($('#giftcard-balance-display').val().replace('$', ''));
        var cartTotal = parseFloat($('.cart-total').text().replace('$', ''));
        var totalDiscount = parseFloat(document.getElementById('total-balance').textContent.replace('(', '').replace(')', '')) || 0;



        if (cartTotal <= 0) {
            ShowToast('Erreur', 'Votre panier est vide. Ajoutez des produits ou des services avant d\'utiliser la carte-cadeau.', 'bg-danger');
            return; 
        }

        var usedGift = Math.min(giftBalance, cartTotal);

        // Ajouter la réduction de la carte-cadeau au total des réductions
        totalDiscount += usedGift;

        var leftAmount = cartTotal - usedGift;
        var remainingGiftBalance = Math.max(giftBalance - usedGift, 0);

        $('.cart-total').text('$' + leftAmount.toFixed(2));
        $('#giftcard-balance-display').val('$' + remainingGiftBalance.toFixed(2));

        $('#gift-balance').text('- ' + '$' + usedGift.toFixed(2));
        // Mettre à jour le montant total de la réduction
        $('#total-balance').text('(' + totalDiscount.toFixed(2) + '$)');

        $('#use-giftcard-btn, .check-balance-btn').prop('disabled', true);
    });
});

        


      

$(document).ready(function () {
    

    $("input[name='giftcard_code'], input[name='montantDisponible']").prop('disabled', true);
    $('#use-giftcard-btn').prop('disabled', true);


    $("#giftcard_checkbox").change(function () {

        if ($(this).is(":checked")) {

            $("input[name='giftcard_code']").prop('disabled', false);
        } else {

            $("input[name='giftcard_code']").prop('disabled', true);
        }
    });
});

$(document).ready(function () {
    $('th[data-sort]').on('click', function () {
        var sortField = $(this).data('sort');
        var sortOrder = $(this).attr('data-sort-order') === 'asc' ? 'desc' : 'asc';
        $(this).attr('data-sort-order', sortOrder);
        ChangeHeaderArrow($(this), sortOrder);
        fetchFilteredProducts(sortField, sortOrder);

    });
});

    function fetchFilteredProducts(sortField = '', sortOrder = 'asc') {

        const catSelectValue = $('select[name="cat_select"]').val();
        const vendorSelectValue = $('select[name="vendor_select"]').val();
        const productQuery = $('input[name="product_search"]').val();



        $.ajax({

            url: filterProductsUrl,
            data: {
                'cat_select': catSelectValue,
                'vendor_select': vendorSelectValue,
                'product_search': productQuery,
                'sort_field': sortField,
                'sort_order': sortOrder
                
            },
            dataType: 'json',
            success: function (response) {
                console.log(response);
                const tbody = $('table tbody');
                tbody.empty();

                response.products.forEach(function (product) {
                    tbody.append(
                        `<tr class="align-middle product-row table-light">
                                <th scope="row" hidden>${product.prod_id}</th>
                                <th hidden>${product.fk_category}</th>
                                <td title='${product.prod_name}' class="table-overflow-field">${product.prod_name}</td>
                                <td>${product.fk_category__cat_name}</td>
                                <td>${product.fk_company__sup_companyname}</td>
                                <td>${product.prod_price.toFixed(2)}$</td>
                                <td>${product.prod_stock}</td>
                        
                                <td>
                                <input type="number" class="form-control quantity-input" value="1" min="1" data-id="${ product.prod_id }"> 
                            </td>
                                <td>
                                <button class="btn btn-extra-sm btn-danger reduce-quantity" data-id="${ product.prod_id }" data-name="${ product.prod_name }" data-price="${ product.prod_price }">-</button>
                                <button class="btn btn-extra-sm btn-success add-to-cart" data-id="${ product.prod_id }" data-name="${product.prod_name}" data-price="${product.prod_price}" data-categories="${product.fk_category}" >+</button>
                            </td>


                            </tr>`
                    );
                });

            
            },

            error: function (xhr, errmsg, err) {
                const tbody = $('table tbody');
                tbody.empty(); // Vide la table avant d'afficher le message d'erreur
                tbody.append(
                    `<tr>
                        <td colspan="8" class="text-center h1">Aucun produit trouvé</td>
                    </tr>`
                );
            
            
            }
        });
    }

    $('select[name="cat_select"], select[name="vendor_select"], input[name="product_search"]').on('change keyup', function () {
        fetchFilteredProducts();
    }
    );

function ChangeHeaderArrow(clickedHeader, sortOrder) {
    $('th[data-sort] i').remove();


    if (sortOrder === 'asc') {
        clickedHeader.append('<i class="bi bi-arrow-down"></i>');
    } else {
        clickedHeader.append('<i class="bi bi-arrow-up"></i>');
    }
}


$(document).ready(function () {
    $('#select_service').change(function() {
        var selected = $(this).find('option:selected');
        var priceInput = $('input[name="serv_price"]'); // Sélecteur pour votre champ de saisie du prix

        if(selected.val() === 'other') {
            // Si "Autre service" est sélectionné, permettre à l'utilisateur de saisir un prix
            priceInput.prop('readonly', false); // Débloquer le champ
            priceInput.val(''); // Effacer le contenu existant

            
        } else {
            // Sinon, afficher le prix du service sélectionné et verrouiller le champ
            priceInput.prop('readonly', true); // Bloquer le champ
            var price = selected.data('price'); // Récupérer le prix depuis l'attribut data-price
            priceInput.val(price); // Définir le prix comme valeur du champ
        }
    });
});

$(document).ready(function () {
    var cartItems = [];

    function updateCartDisplay() {
        var subtotal =  0;
        $('.cart-items').empty();

        cartItems.forEach(function (item, index) {
            subtotal += item.price * item.quantity;
            $('.cart-items').append(`
                <div class="d-flex justify-content-between align-items-center">
                    <span>${item.name}: $${(item.price * item.quantity).toFixed(2)}</span>
                    <input type="number" class="form-control quantity-input" data-index="${index}" value="${item.quantity}" style="width:  60px;">
                    <button class="btn btn-danger btn-extra-sm remove-item" data-index="${index}"><i class="bi bi-trash"></i></button>
                   
                </div>
            `);
        });

        if (cartItems.length ===  0) {
            $('.cart-items').append('<p class="text-center">Votre panier est vide</p>');
            $('#gift-balance').text('0.00$');
            $('#points-balance').text('0.00$');
            $('#total-balance').text('0.00$');
            $('.cart-subtotal').text('$0.00');
            $('.cart-tps').text('$0.00');
            $('.cart-tvq').text('$0.00');
            $('.cart-total').text('$0.00');
            

        } else {
            var tps = (parseFloat($('#tps_value').data('value')) /  100) * subtotal;
            var tvq = (parseFloat($('#tvq_value').data('value')) /  100) * subtotal;
            var total = subtotal + tps + tvq;

            $('.cart-subtotal').text(`$${subtotal.toFixed(2)}`);
            $('.cart-tps').text(`$${tps.toFixed(2)}`);
            $('.cart-tvq').text(`$${tvq.toFixed(2)}`);
            $('.cart-total').text(`$${total.toFixed(2)}`);
            $('.cart-pretotal').text(`$${total.toFixed(2)}`);
        }
    }
    $(document).on('input', '.quantity-input', function () {
        var index = $(this).data('index');
        var newQuantity = parseInt($(this).val()) || 0;


        if (cartItems[index]) {
            cartItems[index].quantity = newQuantity;
            updateCartDisplay();
        }
    });

    $(document).on('click', '.remove-item', function () {
        var indexToRemove = $(this).data('index');
        cartItems.splice(indexToRemove, 1);    
        updateCartDisplay();
    });
    $(document).on('click', '.reduce-quantity', function () {
        var id = $(this).data('id');
        var name = $(this).data('name');
        var price = parseFloat($(this).data('price'));
        var quantityInput = $(`input.quantity-input[data-id='${id}']`);
        var quantity = parseInt(quantityInput.val(), 10);
       

        var productExists = cartItems.find(item => item.id === id);
        if (productExists) {
            productExists.quantity -= quantity;
            if (productExists.quantity <= 0) {
                cartItems = cartItems.filter(item => item.id !== id);
            }
           

    
        }
        
        
        updateCartDisplay();
    
    });

    $(document).ready(function() {
        $('#lockButton').click(function() {
          $('#pinlockModal').modal({
            backdrop: 'static',
            keyboard: false
          });
          $('#pinlockModal').modal('show');
        });
      });

    $(document).ready(function () {

    

       

        $(document).on('click', '.add-to-cart', function () {
            var id = $(this).data('id');
            var name = $(this).data('name');
            var price = parseFloat($(this).data('price'));
            var quantityInput = $(`input.quantity-input[data-id='${id}']`);
            var quantity = parseInt(quantityInput.val(), 10);
            var instock = $(this).data('stock');
            var categories = $(this).data('categories');
        
            console.log(categories);
            console.log(name);


            var type = "product";
            var productExists = cartItems.find(item => item.id === id);
            if (instock <= 0 || instock < quantity) {
                ShowToast('Erreur', 'Le produit est en rupture de stock ou en quantité inférieur a celle demandé.', 'bg-danger');
                return;
            }

                if (productExists) {
                productExists.quantity += quantity;
                }else {
                cartItems.push({ id: id, name: name, price: price, quantity: quantity, type: type});
                }
                quantityInput.val(1);
            
            
            updateCartDisplay();
        });

        $('#clear-cart').click(function () {
            cartItems = []; 

          
            updateCartDisplay(); 
        });
    });


    $('#add-service-btn').click(function () {
        var selectedServiceId = $('#select_service').val();
        var selectedServiceName = $('#select_service option:selected').text();
        var selectedServicePrice;
        selectedServicePrice = parseFloat($('#select_service option:selected').data('price'));
    

            
        
    
        // Vérification pour s'assurer que le prix est un nombre valide
        if (!selectedServiceId || isNaN(selectedServicePrice) || selectedServicePrice <= 0) {
            ShowToast('Erreur', 'Veuillez sélectionner un service.', 'bg-danger')
            return; // Arrêter l'exécution si aucun service n'est sélectionné ou si le prix n'est pas valide
        }
    
        // Vérifier si le service existe déjà dans le panier
        var existingService = cartItems.find(item => item.id === selectedServiceId);
        if (existingService) {
            existingService.quantity += 1; // Augmenter la quantité si le service existe déjà
        } else {
            
            // Ajouter le nouveau service au panier
            cartItems.push({
                id: selectedServiceId,
                name: selectedServiceName,
                price: selectedServicePrice,
                quantity: 1,
                type: "service",
                
            });
            
        }
    
        updateCartDisplay(); // Mettre à jour l'affichage du panier
    });
    




    $('#client-form').submit(function (event) {
        event.preventDefault();  


        var url = '/caisse/save_infos_customer/';

    
        $(this).attr('action', url);

      
        $.ajax({
            url: url,
            type: $(this).attr('method'),
            data: $(this).serialize(),
            success: function (response) {
                ShowToast('Succès', response.message, 'bg-success');  
                if (response.selected_customer_id) {
                    $('#id_selected_customer_id').val(response.selected_customer_id);
                }
              
            },
            error: function (xhr, errmsg, err) {
                alert(xhr.responseJSON.error || 'Erreur lors de la sauvegarde des informations client.');
            }
        });
    });

    $('#addCustomerModal').on('hidden.bs.modal', function (e) {
        // Réinitialiser les champs du formulaire en supprimant les valeurs saisies précédemment
        $('#add-customer-form')[0].reset();
    });
    // Lorsque le bouton avec l'attribut name="newcustomer_btn" est cliqué
    $('button[name="newcustomer_btn"]').click(function () {
        // Ouvrir la modale avec l'ID "addCustomerModal"
        $('#addCustomerModal').modal('show');
    });

    $('#save-new-customer').click(function () {
        var formData = $('#add-customer-form').serialize();
        $.ajax({
            type: "POST",
            url: "/caisse/add_new_customer/",
            data: formData, 
            success: function (response) {
                ShowToast('Succès', response.message, 'bg-success');
                $('#addCustomerModal').modal('hide');
            },
            error: function (xhr, errmsg, err) {
                ShowToast('Erreur', 'Erreur lors de l\'ajout du client.', 'bg-danger');
            }
        });
    });

    $('#use-points-btn').click(function() {
        var pointsBalance = parseFloat($('#id_total_credits').val());
        var cartTotal = parseFloat($('.cart-total').text().replace('$', ''));
        var totalDiscount = parseFloat(document.getElementById('total-balance').textContent.replace('(', '').replace(')', '')) || 0;



        if (cartTotal <= 0) {
            ShowToast('Erreur', 'Votre panier est vide. Ajoutez des produits ou des services avant d\'utiliser les points.', 'bg-danger');
            return; 
        }

        var usablePointsValue = Math.floor(pointsBalance / 100);
        var pointsDiscount = Math.min(usablePointsValue, cartTotal); // S'assurer que la réduction ne dépasse pas le total du panier

        // Ajouter la réduction des points au total des réductions
        totalDiscount += pointsDiscount;

        // Calculer le montant restant après la réduction
        var leftCartAmount = cartTotal - pointsDiscount;

        // Calculer le solde restant des points
        var remainingPointsBalance = Math.max(pointsBalance - (pointsDiscount * 100), 0);

        // Mettre à jour le montant total du panier
        $('.cart-total').text('$' + leftCartAmount.toFixed(2));

        $('#points-balance').text('- ' + '$' + pointsDiscount.toFixed(2));

        // Mettre à jour le solde restant des points
        $('#id_total_credits').val(remainingPointsBalance);

        // Mettre à jour le montant total de la réduction
        $('#total-balance').text('(' + totalDiscount.toFixed(2) + '$)');

        $('#use-points-btn').prop('disabled', true);
    });

    





    $('#pay-btn').click(function() {
    if (cartItems.length === 0) {
        ShowToast('Erreur', 'Votre panier est vide. Ajoutez des produits ou des services avant de payer.', 'bg-danger');
        return;
    }
    if ($('#id_selected_customer_id').val() === '') {
        ShowToast('Erreur', 'Veuillez sélectionner un client avant de payer.', 'bg-danger');
        return;
    }
    if ($('#payment-method').val() === '') {
        ShowToast('Erreur', 'Veuillez sélectionner un mode de paiement.', 'bg-danger');
        return;
    }
    // if (parseFloat($('.cart-total').text().replace('$', '')) <= 0) {

    //     ShowToast('Erreur', 'Le montant total de la facture doit être supérieur à 0.', 'bg-danger');
    //     return;
    // }

        




        $('#paymentConfirmationModal').modal('show');
       
    });

    $('#confirm-payment').click(function() {

        
        
       
       
        var giftcardUsed = $('#gift-balance').text().replace('$', '').replace('-', '').trim().replace(' ', '');
        var pointsUsed = $('#points-balance').text().replace('$', '').replace('-', '').trim().replace(' ', '');
        var dataToSend = {
            cartTotal: $('.cart-pretotal').text().replace('$', ''),
            subtotal: $('.cart-subtotal').text().replace('$', ''),
            userID: parseInt($('#id_selected_customer_id').val()),
            tps: $('.cart-tps').text().replace('$', ''),
            tvq: $('.cart-tvq').text().replace('$', ''),
            totalDiscount: parseFloat(document.getElementById('total-balance').textContent.replace('(', '').replace(')', '')) || 0,
            location: "En boutique",
            paymentMethod: $('#payment-method').val(),
            status: "Complété",
            cartItems: cartItems,
            pointsUsed: pointsUsed,
            giftcardUsed: giftcardUsed || 0,
            giftcardCode: $('#giftcard-code-input').val(),
            pointsRatio: (parseFloat($('#points-ratio').val())) || 0,
            
        };

    
        $.ajax({
            url: '/caisse/create_invoice/', 
            type: 'POST',
            contentType: 'application/json',
            data: JSON.stringify(dataToSend),
            success: function(response) {
               
      
                console.log(response.message);
                $('#invoice_id').val(response.invoice_id);

                if (response.giftcard_code) {
                    alert('La carte-cadeau a étéé créer avec succès. Le code de la carte-cadeau est: ' + response.giftcard_code);
                }
                



                else
                $('#paymentConfirmationModal').modal('show');
            },
            error: function(error) {
                // Gérez les erreurs
                console.error("Error creating invoice: ", error);
            }
        });
        $('#paymentConfirmationModal').modal('hide');
        $('#printInvoiceModal').modal('show');
      
    
    });
});

$('#print_invoice_confirm').click(function() {
    var invoiceId = $('#invoice_id').val(); 
    
    if (invoiceId) {
        var printURL = '/caisse/print_invoice/' + invoiceId; 
        window.open(printURL, '_blank');
        location.reload(); 
    }
    
});

$('#reset-btn').click(function() {
    location.reload();
});



        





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


