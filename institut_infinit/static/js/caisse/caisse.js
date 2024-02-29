function resetPage() {
    location.reload();
}

function returnToAdmin() {
    window.location.href = '/admin/homepage';
}

function checkPin() {
    var pin = $('#pinInput').val();
    var unlockPin = $('#unlock-pin').val();




    if (pin == unlockPin) {
        localStorage.setItem('isLocked', 'false');
        $('#pinlockModal').modal('hide');
    } else {
        Swal.fire({
            icon: 'error',
            title: 'Oops...',
            text: 'PIN incorrect. Veuillez réessayer.',
        });
    }
}
$(document).ready(function () {
    var isLocked = localStorage.getItem('isLocked') === 'true';
    if (isLocked) {

        $('#pinlockModal').modal({
            backdrop: 'static',
            keyboard: false
        });
        $('#pinlockModal').modal('show');
    }
});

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
            $('#id_search_customer').val('Client inconnu');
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

                $('#giftcard-balance-display').val('$' + response.balance.toFixed(2));
                $('#use-giftcard-btn').prop('disabled', false);
                $('check-balance-btn').prop('disabled', true);
            },
            error: function (xhr, errmsg, err) {
                Swal.fire({
                    icon: 'question',
                    title: xhr.responseJSON.error,
                    text: 'Verifier le code de la carte-cadeau.',
                });


            }
        });
    });
});

$(document).ready(function () {
    $('#use-giftcard-btn').click(function () {
        var giftBalance = parseFloat($('#giftcard-balance-display').val().replace('$', ''));
        var cartTotal = parseFloat($('.cart-total').text().replace('$', ''));
        var totalDiscount = parseFloat(document.getElementById('total-balance').textContent.replace('(', '').replace(')', '')) || 0;



        if (cartTotal <= 0) {
            ShowToast('Erreur', 'Votre panier est vide. Ajoutez des produits ou des services avant d\'utiliser la carte-cadeau.', 'bg-danger');
            return;
        }

        var usedGift = Math.min(giftBalance, cartTotal);


        totalDiscount += usedGift;

        var leftAmount = cartTotal - usedGift;
        var remainingGiftBalance = Math.max(giftBalance - usedGift, 0);

        $('.cart-total').text('$' + leftAmount.toFixed(2));
        $('#giftcard-balance-display').val('$' + remainingGiftBalance.toFixed(2));

        $('#gift-balance').text('- ' + '$' + usedGift.toFixed(2));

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
           
            const tbody = $('table tbody');
            tbody.empty();

            response.products.forEach(function (product) {
                tbody.append(
                    `<tr class="align-middle product-row table-light">
                                <th scope="row" hidden>${product.prod_id}</th>
                                <th hidden>${product.fk_category}</th>
                                <td class="text-start ps-3"  data-toggle="toggletip">${ product.prod_name }</td>
                                <td class="text-center">${ product.fk_category__cat_name }</td>
                                <td class="text-center">${ product.fk_company__sup_companyname }</td>
                                <td class="text-center">${ product.prod_price.toFixed(2) }$</td>
                                <td class="text-center">${ product.prod_stock }</td>
                                <td>
                                    <div class="input-group input-group-sm px-3">
                                        <button class="btn btn-danger reduce-quantity btn-qty" type="button" data-id="${ product.prod_id }" data-name="${ product.prod_name }" data-price="${ product.prod_price }" style="opacity: 0.85;">-</button>
                                        <input type="text"  id="producttable-qty" class="form-control quantity-input text-center" value="1" min="1" data-id="${ product.prod_id }">
                                        <button class="btn btn-success add-to-cart btn-qty" type="button" data-id="${ product.prod_id }" data-name="${ product.prod_name }" data-price="${ product.prod_price }" data-stock="${product.prod_stock}" data-categories="${product.fk_category}" style="opacity: 0.85;">+</button>
                                    </div>
                                </td>
                              </tr>`
                );
            });


        },

        error: function (xhr, errmsg, err) {
            const tbody = $('table tbody');
            tbody.empty();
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
    $('#select_service').change(function () {
        var selected = $(this).find('option:selected');
        var priceInput = $('input[name="serv_price"]');

        if (selected.val() === 'other') {

            priceInput.prop('readonly', false);
            priceInput.val('');


        } else {

            priceInput.prop('readonly', true);
            var price = selected.data('price');
            priceInput.val(price);
        }
    });
});

$(document).ready(function () {
    var cartItems = [];

    function updateCartDisplay() {
        var subtotal = 0;
        var noTaxableTotal = 0;
        $('.cart-items').empty();

        cartItems.forEach(function (item, index) {
            subtotal += item.price * item.quantity;
            if (item.taxable === false) {
                noTaxableTotal += item.price * item.quantity;
            }
            $('.cart-items').append(`

            <div class="mb-2">
            <div><strong>${item.name}</strong></div>
            <div class="d-flex justify-content-between align-items-center text-muted">
              <div class="quantity-price-controller d-flex align-items-center">
              
                <span class="mx-1 text-gray"  text-align: center;">${item.quantity} x $${item.price.toFixed(2)}</span>
              </div>
           
              <span>$${(item.price * item.quantity).toFixed(2)}</span>
            
              <button class="btn btn-outline-danger btn-sm remove-item">
                <i class="bi bi-trash"></i>
              </button>
            </div>
          </div>
                    
            `);
            
        });

        if (cartItems.length === 0) {
            $('.cart-items').append('<p class="text-muted text-center">Votre panier est vide</p>');
            $('#gift-balance').text('0.00$');
            $('#points-balance').text('0.00$');
            $('#total-balance').text('0.00$');
            $('.cart-subtotal').text('$0.00');
            $('.cart-tps').text('$0.00');
            $('.cart-tvq').text('$0.00');
            $('.cart-total').text('$0.00');
            $('.cart-pretotal').text('$0.00');
            


        } else {
            var taxableSubtotal = subtotal - noTaxableTotal;
            var tps = (parseFloat($('#tps_value').data('value')) / 100) * taxableSubtotal;
            var tvq = (parseFloat($('#tvq_value').data('value')) / 100) * taxableSubtotal;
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
        console.log(noTaxableTotal);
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

    $(document).ready(function () {
        $('#lockButton').click(function () {
            localStorage.setItem('isLocked', 'true');
            $('#pinlockModal').modal({
                backdrop: 'static',
                keyboard: false
            });
            $('#pinlockModal').modal('show');
        });
    });

    $(document).ready(function () {
        var noTaxableTotal = 0;





        $(document).on('click', '.add-to-cart', function () {
            var id = $(this).data('id');
            var name = $(this).data('name');
            var price = parseFloat($(this).data('price'));
            var quantityInput = $(`input.quantity-input[data-id='${id}']`);
            var quantity = parseInt(quantityInput.val(), 10);
            var instock = $(this).data('stock');
            var categories = $(this).data('categories');
            var type = "product";
            var productExists = cartItems.find(item => item.id === id);
            

         
            
            
        
      
          
        
            
           
            if (instock <= 0 || instock < quantity) {
                ShowToast('Erreur', 'Quantité demandée dépasse le stock disponible.', 'bg-danger');
                return;
            }
           
            
            if (productExists) {
            
               
                productExists.quantity += quantity;
                instock -= quantity;
                
            } else {
                cartItems.push({
                     id: id,
                     name: name, 
                     price: price, 
                     quantity: quantity, 
                     type: type ,
                     taxable: (categories !== 9595)
                    
                    });
                instock -= quantity;
            }
            quantityInput.val(1);
            $(this).data('stock', instock);

         
            
            
          
        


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






        if (!selectedServiceId || isNaN(selectedServicePrice) || selectedServicePrice <= 0) {
            ShowToast('Erreur', 'Veuillez sélectionner un service.', 'bg-danger')
            return;
        }


        var existingService = cartItems.find(item => item.id === selectedServiceId);
        if (existingService) {
            existingService.quantity += 1;
        } else {


            cartItems.push({
                id: selectedServiceId,
                name: selectedServiceName,
                price: selectedServicePrice,
                quantity: 1,
                type: "service",
             

            });

        }

        updateCartDisplay();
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

        $('#add-customer-form')[0].reset();
    });

    $('#printInvoiceModal').on('hidden.bs.modal', function (e) {
        location.reload();
    });



    $('button[name="newcustomer_btn"]').click(function () {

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

    $('#use-points-btn').click(function () {
        var pointsBalance = parseFloat($('#id_total_credits').val());
        var cartTotal = parseFloat($('.cart-total').text().replace('$', ''));
        var totalDiscount = parseFloat(document.getElementById('total-balance').textContent.replace('(', '').replace(')', '')) || 0;



        if (cartTotal <= 0) {
            ShowToast('Erreur', 'Votre panier est vide. Ajoutez des produits ou des services avant d\'utiliser les points.', 'bg-danger');
            return;
        }

        var usablePointsValue = Math.floor(pointsBalance / 100);
        var pointsDiscount = Math.min(usablePointsValue, cartTotal);


        totalDiscount += pointsDiscount;


        var leftCartAmount = cartTotal - pointsDiscount;


        var remainingPointsBalance = Math.max(pointsBalance - (pointsDiscount * 100), 0);


        $('.cart-total').text('$' + leftCartAmount.toFixed(2));

        $('#points-balance').text('- ' + '$' + pointsDiscount.toFixed(2));


        $('#id_total_credits').val(remainingPointsBalance);


        $('#total-balance').text('(' + totalDiscount.toFixed(2) + '$)');

        $('#use-points-btn').prop('disabled', true);
    });







    $('#pay-btn').click(function () {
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











        $('#paymentConfirmationModal').modal('show');

    });

    $('#confirm-payment').click(function () {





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
            success: function (response) {


               
                


                $('#invoice_id').val(response.invoice_id);

                if (response["giftcards"].length > 0) {
                    
                    var giftcardsDetails = response["giftcards"].map(function(giftcard, index) {
                        
                        
                        return "Carte cadeau #" + (index + 1) + " - Valeur: $" + giftcard.giftcard_balance.toFixed(2) + ", Code: " + giftcard.giftcard_code;
                    }).join("<br>"); 
                
                    Swal.fire({
                        title: 'Cartes-cadeaux créées avec succès!',
                        html: "Détails des cartes-cadeaux:<br>" + giftcardsDetails, 
                        icon: 'success',
                        confirmButtonText: 'OK',
                        width: '600px',
                        heightAuto: false,
                        customClass: {
                            popup: 'swal2-popup',
                            content: 'swal2-content'
                        },
            
                    });
                }
                    




                else
                    $('#paymentConfirmationModal').modal('show');
            },
            error: function (error) {

                console.error("Error creating invoice: ", error);
            }
        });
        
        $('#paymentConfirmationModal').modal('hide');
       
        $('#printInvoiceModal').modal('show');
        


    });
});

$('#print_invoice_confirm').click(function () {
    var invoiceId = $('#invoice_id').val();

    if (invoiceId) {
        var printURL = '/caisse/print_invoice/' + invoiceId;
        window.open(printURL, '_blank');
        location.reload();
    }

});

$('#reset-btn').click(function () {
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


