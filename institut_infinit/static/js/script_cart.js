window.onload = function() {
    paypal.Buttons({
        createOrder: function(data, actions) {
            return actions.order.create({
                purchase_units: [{
                    description: 'Liste des produits et services de votre panier.',
                    //montant de la transaction
                    amount: {
                        value: parseFloat(document.getElementById("cart-total").innerHTML.replace('$', '')),
                    }
                }]
            });
        },
        //fonction et action de la transaction si elle est approuvée
        onApprove: function(data, actions) {
            return actions.order.capture().then(function(details) {
                let form = document.getElementById('form_confirm_payment');
                form.submit();
                // window.location.href = "/finalizepayment";
            });
        },
        //fonction et action de la transaction si elle est refusée
        onError: function(err) {
            console.error('Erreur Paiement :',err);
        }
    }).render('#paypal-button-container');
};

document.addEventListener('DOMContentLoaded', function ()
{
    let recommandationProdCheck = document.getElementById("recommandation");

    let shippingCheck = document.getElementById("shipping");
    let useSameAddressCheck = "";

    recommandationProdCheck.addEventListener("change", unlockEmployees);

    shippingCheck.addEventListener("change", showSameAddress);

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

    function showSameAddress()
    {
        if (shippingCheck.checked == true)
        {
            document.getElementById("shippingCheck").insertAdjacentHTML("afterend", "<div id='shippingTo' class='card_cart_product "
            + "d-flex flex-row-reverse justify-content-between align-items-center mb-3'>"
            + "<div id='shippingToCheck' class='w-100'>"
            + "<div class='d-flex flex-row-reverse'>"
            + "<div class='d-flex justify-content-center'>"
            + "<p class='me-2 mb-0'>Utiliser la même adresse de facturation pour la livraison</p>"
            + "<input class='form-check-input' type='checkbox' checked='true' id='useSameAddress' name='useSameAddress' value='yes'>"
            + "</div>"
            + "</div>"
            + "</div>"
            + "</div>");

            useSameAddressCheck = document.getElementById("useSameAddress")
            useSameAddressCheck.addEventListener("change", showNewAddress);
        }
        else
        {
            document.getElementById("shippingTo").remove();
        }
    }

    function showNewAddress()
    {
        if(useSameAddressCheck.checked == false)
        {
            document.getElementById("shippingToCheck").insertAdjacentHTML("beforeend", "<div id='addressShipping'>"
            + "<div class='form-floating mb-1 col-md-3 mt-1 w-100'>"
            + "<input type='text' class='form-control' id='shippingAddress' name='shippingAddress' placeholder='Adresse complete' required>"
            + "<label for='shippingAddress'>Adresse complete</label>"
            + "</div>"
            + "<div class='d-flex justify-content-between'>"
            + "<div class='form-floating mb-1 col-md-3 mt-1' style='width: 24%;'>"
            + "<input type='text' class='form-control' id='postalCode' name='postalCode' placeholder='Code postal' required>"
            + "<label for='postalCode'>Code postal</label>"
            + "</div>"
            + "<div class='form-floating mb-1 col-md-3 mt-1' style='width: 24%;'>"
            + "<input type='text' class='form-control' id='city' name='city' placeholder='Ville' required>"
            + "<label for='city'>Ville</label>"
            + "</div>"
            + "<div class='form-floating mb-1 col-md-3 mt-1' style='width: 24%;'>"
            + "<input type='text' class='form-control' id='region' name='region' placeholder='Région' required>"
            + "<label for='region'>Région</label>"
            + "</div>"
            + "<div class='form-floating mb-1 col-md-3 mt-1' style='width: 24%;'>"
            + "<input type='text' class='form-control' id='country' name='country' placeholder='Pays' required>"
            + "<label for='country'>Pays</label>"
            + "</div>"
            + "</div>"
            + "</div>");
        }
        else
        {
            document.getElementById("addressShipping").remove();
        }
    }
});

 
 