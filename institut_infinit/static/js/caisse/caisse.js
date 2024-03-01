/* eslint-disable no-undef */
/* eslint-disable no-unused-vars */


//----Variables----
let cartItems = [];
let noTaxableTotal = 0;
//----End Variables----


//-----------------General Functions----------------

//fonction pour afficher des Toasts
function ShowToast(customHeader, customBody, headerClass) {

	const header = customHeader;
	const body = customBody;
	const toastLive = document.getElementById("liveToast");
	const toastHeader = toastLive.querySelector(".toast-header strong");
	const toastHeaderContainer = toastLive.querySelector(".toast-header");
	const toastBody = toastLive.querySelector(".toast-body");

	toastHeader.textContent = header;
	toastHeaderContainer.className = "toast-header " + headerClass;
	toastBody.textContent = body;

	const toastBootstrap = new bootstrap.Toast(toastLive);
	toastBootstrap.show();
}

//fonction pour le bouton de retour a admin
function returnToAdmin() {
	window.location.href = "/admin/homepage";
}
//-----------------End General Functions----------------


//-----------------Caisse Functions----------------

//fonction pour la verification du pin de la caisse
function checkPin() {
	let pin = $("#pinInput").val();
	let unlockPin = $("#unlock-pin").val();

	if (pin == unlockPin) {
		localStorage.setItem("isLocked", "false");
		$("#pinlockModal").modal("hide");
	} else {
		Swal.fire({
			icon: "error",
			title: "Erreur",
			text: "PIN incorrect. Veuillez réessayer.",
		});
	}
}
//-----------------End Caisse Functions----------------


//-----------------Cart Functions----------------

function updateCartDisplay() {
	let subtotal = 0;
	noTaxableTotal = 0;
	$(".cart-items").empty();

	cartItems.forEach(function (item, index) {
		subtotal += item.price * item.quantity;
		if (item.taxable === false) {
			noTaxableTotal += item.price * item.quantity;
		}
		$(".cart-items").append(`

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
		$(".cart-items").append("<p class=\"text-muted text-center\">Votre panier est vide</p>");
		$("#gift-balance").text("0.00$");
		$("#points-balance").text("0.00$");
		$("#total-balance").text("0.00$");
		$(".cart-subtotal").text("$0.00");
		$(".cart-tps").text("$0.00");
		$(".cart-tvq").text("$0.00");
		$(".cart-total").text("$0.00");
		$(".cart-pretotal").text("$0.00");
            


	} else {
        let taxableSubtotal = subtotal - noTaxableTotal;
        let tps = (parseFloat($("#tps_value").data("value")) / 100) * taxableSubtotal;
        let tvq = (parseFloat($("#tvq_value").data("value")) / 100) * taxableSubtotal;
        let totalDiscount = parseFloat(document.getElementById("total-balance").textContent.replace("(", "").replace(")", "")) || 0;
        let pretotal = subtotal + tps + tvq ;
        let total = subtotal + tps + tvq - totalDiscount ;
   
 
        $(".cart-subtotal").text(`$${subtotal.toFixed(2)}`);
        $(".cart-tps").text(`$${tps.toFixed(2)}`);
        $(".cart-tvq").text(`$${tvq.toFixed(2)}`);
        $(".cart-total").text(`$${total.toFixed(2)}`);
        $(".cart-pretotal").text(`$${pretotal.toFixed(2)}`);
 
    }
}
//-----------------End Cart Functions----------------


//-----------------Products & Services Functions----------------

//fonction pour  filtrer les produits selon les categories et les fournisseurs et les afficher
function fetchFilteredProducts(sortField = "", sortOrder = "asc") {

	//recuperation des valeurs des select et input de categories et fournisseurs et recherche pour les envoyer a la vue par ajax
	const catSelectValue = $("select[name=\"cat_select\"]").val();
	const vendorSelectValue = $("select[name=\"vendor_select\"]").val();
	const productQuery = $("input[name=\"product_search\"]").val();


	//envoie des valeurs par ajax a la vue pour filtrer les produits
	$.ajax({

		url: filterProductsUrl,
		data: {
			"cat_select": catSelectValue,
			"vendor_select": vendorSelectValue,
			"product_search": productQuery,
			"sort_field": sortField,
			"sort_order": sortOrder

		},
		dataType: "json",
		//si la requete reussi on affiche les produits dans le tableau
		success: function (response) {
           
			const tbody = $("table tbody");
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
		//si la requete echoue on nettoie le tableau et on affiche un message d'erreur dans le tableau "Aucun produit trouvé"
		error: function (xhr, errmsg, err) {
			const tbody = $("table tbody");
			tbody.empty();
			tbody.append(
				`<tr>
                        <td colspan="8" class="text-center h1">Aucun produit trouvé</td>
                    </tr>`
			);


		}
	});
}

//fonction pour changer la fleche de tri dans l'en-tete du tableau  de l'en-tete cliqué
function ChangeHeaderArrow(clickedHeader, sortOrder) {
	//suppression de la fleche de tri dans les autres en-tetes
	$("th[data-sort] i").remove();
	//changemnt de la fleche de tri dans l'en-tete cliqué selon l'ordre de tri selectionné
	if (sortOrder === "asc") {
		clickedHeader.append("<i class=\"bi bi-arrow-down\"></i>");
	} else {
		clickedHeader.append("<i class=\"bi bi-arrow-up\"></i>");
	}
}
//-----------------End Products & Services Functions----------------




//attente du chargement du document
$(document).ready(function () {

	//*----------Giftcard & Points----------------*

	//desactivation des champs de code de carte-cadeau et de montant disponible si le checkbox de carte-cadeau n'est pas coché
	$("input[name='giftcard_code'], input[name='montantDisponible']").prop("disabled", true);
	$("#use-giftcard-btn").prop("disabled", true);
	$("#giftcard_checkbox").change(function () {

		if ($(this).is(":checked")) {
			$("input[name='giftcard_code']").prop("disabled", false);
		} else {
			$("input[name='giftcard_code']").prop("disabled", true);
		}
	});


	//Recherche des cartes-cadeaux par code et affichage du solde de la carte-cadeau
	$(".check-balance-btn").click(function (e) {
	//empecher le rechargement de la page lors de la soumission du formulaire     
		e.preventDefault();

		let giftcardCode = $("#giftcard-code-input").val();
		let csrfToken = $("[name=\"csrfmiddlewaretoken\"]").val();
		//requette ajax pour recuperer le solde de la carte-cadeau selon le code entré grace a la vue check_giftcard_balance
		$.ajax({
			url: "/caisse/check_giftcard_balance/",
			type: "POST",
			data: {
				"giftcard_code": giftcardCode,
				"csrfmiddlewaretoken": csrfToken
			},

			//si la requete reussi on affiche le solde de la carte-cadeau dans l'input de solde de la carte-cadeau et on active le bouton d'utilisation de la carte-cadeau si le solde est superieur a 0
			success: function (response) {

				$("#giftcard-balance-display").val("$" + response.balance.toFixed(2));
				$("#use-giftcard-btn").prop("disabled", false);
				$("check-balance-btn").prop("disabled", true);
			},
			//si la requete echoue on affiche un message d'erreur a l'aide de sweetalert
			error: function (xhr, errmsg, err) {
				Swal.fire({
					icon: "question",
					title: xhr.responseJSON.error,
					text: "Verifier le code de la carte-cadeau.",
				});
			}
		});
	});


	//fonction pour l'utilisation de la carte-cadeau
	$("#use-giftcard-btn").click(function () {
	//recuperation du solde de la carte-cadeau, du total du panier et du solde total des cartes-cadeaux utilisées
		let giftBalance = parseFloat($("#giftcard-balance-display").val().replace("$", ""));
		let cartTotal = parseFloat($(".cart-total").text().replace("$", ""));
		let totalDiscount = parseFloat(document.getElementById("total-balance").textContent.replace("(", "").replace(")", "")) || 0;

		//si le total du panier est inferieur ou egal a 0 on affiche un toast d'erreur
		if (cartTotal <= 0) {
			ShowToast("Erreur", "Votre panier est vide. Ajoutez des produits ou des services avant d'utiliser la carte-cadeau.", "bg-danger");
			return;
		}

		//on calcule le montant de la carte-cadeau utilisé et on met a jour le solde  de la carte-cadeau et le total des cartes-cadeaux si plusieurs cartes-cadeaux sont utilisées ou 
		//si des points sont également utilisés afin de mettre a jour le total du panier
		let usedGift = Math.min(giftBalance, cartTotal);
		let leftAmount = cartTotal - usedGift;
		let remainingGiftBalance = Math.max(giftBalance - usedGift, 0);
		totalDiscount += usedGift;

		$(".cart-total").text("$" + leftAmount.toFixed(2));
		$("#giftcard-balance-display").val("$" + remainingGiftBalance.toFixed(2));
		$("#gift-balance").text("- " + "$" + usedGift.toFixed(2));
		$("#total-balance").text("(" + totalDiscount.toFixed(2) + "$)");

		//desactivation du bouton d'utilisation de la carte-cadeau aprers son utilisation
		$("#use-giftcard-btn, .check-balance-btn").prop("disabled", true);
	});

	//utilisation des points pour le paiement lors du click sur le bouton utiliser pour les points
	$("#use-points-btn").click(function () {

		//recuperation des points disponibles, du total du panier et du solde total de reduction  soit des points ou des cartes-cadeaux utilisées si tel est le cas
		let pointsBalance = parseFloat($("#id_total_credits").val());
		let cartTotal = parseFloat($(".cart-total").text().replace("$", ""));
		let totalDiscount = parseFloat(document.getElementById("total-balance").textContent.replace("(", "").replace(")", "")) || 0;

		//si le total du panier est inferieur ou egal a 0 on affiche un toast d'erreur afin d'indiquer que le panier est vide donc on ne peut pas utiliser les points
		if (cartTotal <= 0) {
			ShowToast("Erreur", "Votre panier est vide. Ajoutez des produits ou des services avant d'utiliser les points.", "bg-danger");
			return;
		}

		//on calcule le montant de reduction des points et on met a jour le solde des points et le total de reduction ainsi que le total du panier
		let usablePointsValue = Math.floor(pointsBalance / 100);
		let pointsDiscount = Math.min(usablePointsValue, cartTotal);
		totalDiscount += pointsDiscount;
		let leftCartAmount = cartTotal - pointsDiscount;
		let remainingPointsBalance = Math.max(pointsBalance - (pointsDiscount * 100), 0);

		//mise a jour de l'affichage du panier et du solde des points restants et du total de reduction ainsi que du montant restant a payer
		$(".cart-total").text("$" + leftCartAmount.toFixed(2));
		$("#points-balance").text("- " + "$" + pointsDiscount.toFixed(2));
		$("#id_total_credits").val(remainingPointsBalance);
		$("#total-balance").text("(" + totalDiscount.toFixed(2) + "$)");
		$("#use-points-btn").prop("disabled", true);
	});

	//-----------------End Giftcard & Points----------------

	//-----------------Customer----------------

	//fonction pour la recherche des clients par nom, prenom, email ou numero de telephone écrit partiellement dans l'input de recherche
	$(".autocomplete-customer").autocomplete({
		source: function (request, response) {

			//appele de la vue django search_customer pour la recherche des clients et récupération des clients trouvés
			$.getJSON("/caisse/search_customer/", { term: request.term }, function (data) {
				response(data);
			});
		},
		//longueur minimale de la chaine de caractere pour lancer la recherche
		minLength: 3,

		//lorsqu'un client est selectionné on remplit les champs du formulaire avec les informations du client selectionné
		select: function (event, ui) {

			$("#id_search_customer").val(ui.item.label);
			$("#id_first_name").val(ui.item.first_name);
			$("#id_last_name").val(ui.item.last_name);
			$("#id_email").val(ui.item.email);
			$("#id_phone").val(ui.item.phone);
			$("#id_total_credits").val(ui.item.total_credits).text(ui.item.total_credits);
			$("#id_selected_customer_id").val(ui.item.selected_customer_id);

			return false;
		}
	});

	//lorsqu'on active le checkbox de client inconnu on desactive les champs du formulaire et on remplit les champs avec les informations du client inconnu pour les clients sans compte
	$("#anonymousCustomerCheck").change(function () {
		if (this.checked) {
			$("#id_search_customer").val("Client inconnu");
			$("#client-form input, #client-form button, #id_search_customer").not("#anonymousCustomerCheck").attr("disabled", true);

			//requette ajax pour recuperer les informations du client inconnu
			$.ajax({
				url: "/caisse/set_anonymous_customer/",
				type: "GET",
				success: function (data) {
					$("#id_first_name").val(data.first_name);
					$("#id_last_name").val(data.last_name);
					$("#id_email").val(data.email);
					$("#id_phone").val(data.phone);
					$("#id_selected_customer_id").val(data.selected_customer_id);
				},

				//en cas d'erreur on affiche un message d'erreur
				error: function (xhr, errmsg, err) {
					alert(xhr.responseJSON.error || "Erreur lors de la récupération du client anonyme.");
				}
			});
		//si le checkbox est desactivé on s'assure que les champs du formulaire sont activés et vides
		} else {
			$("#client-form input, #client-form button").attr("disabled", false);
			$("#id_search_customer").attr("disabled", false);
			$("#client-form").find("input[type=text], input[type=number]").val("");
		}
	});

    
	//fonction pour le bouton de sauvegarde des informations du client et mise a jour des informations du client dans la BD
	$("#client-form").submit(function (e) {

		//empecher le rechargement de la page lors de la soumission du formulaire
		e.preventDefault();
		//envoie des informations du client par ajax a la vue save_infos_customer pour les sauvegarder dans la BD
		let url = "/caisse/save_infos_customer/";
		$(this).attr("action", url);

		$.ajax({
			url: url,
			type: $(this).attr("method"),
			data: $(this).serialize(),

			//si la requete reussi on affiche un toast de succes et on met a jour lles informations du client 
			success: function (response) {
				ShowToast("Succès", response.message, "bg-success");
				if (response.selected_customer_id) {
					$("#id_selected_customer_id").val(response.selected_customer_id);
				}
			},

			//si la requete echoue on affiche un toast d'erreur
			error: function (xhr, errmsg, err) {
				alert(xhr.responseJSON.error || "Erreur lors de la sauvegarde des informations client.");
			}
		});
	});

	//on affiche la modal de confirmation de paiement lors du click sur le bouton de payer pour confirmer que le paiement a bien été effectué car il est impossible de verifier du coté du paiement sur place
	$("button[name=\"newcustomer_btn\"]").click(function () {
		$("#addCustomerModal").modal("show");
	});

	//fonction pour ajout d'un nouveau client et mise a jour des informations du client dans la BD
	$("#save-new-customer").click(function () {
	//envoie des informations du client par ajax a la vue add_new_customer pour les sauvegarder dans la BD 
		let formData = $("#add-customer-form").serialize();
		$.ajax({
			type: "POST",
			url: "/caisse/add_new_customer/",
			data: formData,

			//si la requete reussi on affiche un toast de succes  qui indique que le client a été ajouté avec succes et on ferme la modal
			success: function (response) {
				ShowToast("Succès", response.message, "bg-success");
				$("#addCustomerModal").modal("hide");
			},

			//si la requete echoue on affiche un toast d'erreur
			error: function (xhr, errmsg, err) {
				ShowToast("Erreur", "Erreur lors de l'ajout du client.", "bg-danger");
			}
		});
	});

	//on s'aassure que les champs du formulaire sont vides lors de la fermeture de la modal d'ajout de client
	$("#addCustomerModal").on("hidden.bs.modal", function (e) {
		$("#add-customer-form")[0].reset();
	});


	//-----------------End Customer----------------
	//-----------------Service & Products----------------
	//appel de la fonction fetchFilteredProducts pour afficher les produits filtrés selon les categories et les fournisseurs

	$("select[name=\"cat_select\"], select[name=\"vendor_select\"], input[name=\"product_search\"]").on("change keyup", function () {
		fetchFilteredProducts();
	}
	);

    
	//fonction pour le tri des produits selon les en-tetes du tableau et changement de la fleche de tri et de l'ordre de tri selon l'en-tete cliqué
	//graçe a la fonction ChangeHeaderArrow et la fonction fetchFilteredProducts pour afficher les produits triés
	$("th[data-sort]").on("click", function () {

		let sortField = $(this).data("sort");
		let sortOrder = $(this).attr("data-sort-order") === "asc" ? "desc" : "asc";
		$(this).attr("data-sort-order", sortOrder);
		ChangeHeaderArrow($(this), sortOrder);
		fetchFilteredProducts(sortField, sortOrder);

	});


	//Selection du service dans le select et affichage du prix du service dans l'input(readonly) de prix du service
	$("#select_service").change(function () {
		let selected = $(this).find("option:selected");
		let priceInput = $("input[name=\"serv_price\"]");
		let price = selected.data("price");

		priceInput.prop("readonly", true);
		priceInput.val(price + "$");
	
	});

	//-----------------End Service & Products----------------
	//-----------------Cart----------------
       

	//fonction pour le changement de la quantité de produit dans le panier et mise a jour du panier
	$(document).on("input", ".quantity-input", function () {

		//recuperation de l'index du produit dans le panier et de la nouvelle quantité
		let index = $(this).data("index");
		let newQuantity = parseInt($(this).val()) || 0;

		//mise a jour de la quantité du produit dans le panier et mise a jour de l'affichage du panier
		if (cartItems[index]) {
			cartItems[index].quantity = newQuantity;
			updateCartDisplay();
		}
	});


	//fonction pour la suppression complete d'un produit du panier et mise a jour du panier
	$(document).on("click", ".remove-item", function () {
	//recuperation de l'index du produit dans le panier et suppression du produit du panier
		let indexToRemove = $(this).data("index");
        
		cartItems.splice(indexToRemove, 1);		
		updateCartDisplay();
	});

	//fonction de reduction de la quantité d'un produit dans le panier et mise a jour du panier
	$(document).on("click", ".reduce-quantity", function () {
	//recuperation de l'id, du nom, du prix et de la quantité du produit a reduire
		let id = $(this).data("id");
		let name = $(this).data("name");
		let price = parseFloat($(this).data("price"));
		let quantityInput = $(`input.quantity-input[data-id='${id}']`);
		let quantity = parseInt(quantityInput.val(), 10);
		let productExists = cartItems.find(item => item.id === id);

		//si la quantité est inferieure ou egale a 1 on supprime le produit du panier sinon on reduit la quantité du produit et on met a jour le panier
		if (productExists) {
			productExists.quantity -= quantity;
			if (productExists.quantity <= 0) {
				cartItems = cartItems.filter(item => item.id !== id);
			}
		}
		updateCartDisplay();
	});

    
	//ajout d'un produit au panier et mise a jour du panier lors du click sur le bouton d'ajout au panier
	$(document).on("click", ".add-to-cart", function () {

		//recuperation de l'id, du nom, du prix, de la quantité et du stock du produit a ajouter au panier
		let id = $(this).data("id");
		let name = $(this).data("name");
		let price = parseFloat($(this).data("price"));
		let quantityInput = $(`input.quantity-input[data-id='${id}']`);
		let quantity = parseInt(quantityInput.val(), 10);
		let instock = $(this).data("stock");
		let categories = $(this).data("categories");
		let type = "product";
		let productExists = cartItems.find(item => item.id === id);       
    
		//si la quantité est inferieure ou egale a 0 ou superieure au stock disponible on affiche un toast d'erreur et on sort de la fonction
		if (instock <= 0 || instock < quantity) {
			ShowToast("Erreur", "Quantité demandée dépasse le stock disponible.", "bg-danger");
			return;
		}           
		//si le produit existe deja dans le panier on met a jour la quantité du produit et on met a jour le stock du produit        
		if (productExists) {           

			productExists.quantity += quantity;
			instock -= quantity;

		//sinon on ajoute le produit au panier et on met a jour le stock du produit dans l'inventaire          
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
		//mise a jour de l'affichage du panier et du stock du produit dans l'inventaire 
		quantityInput.val(1);
		$(this).data("stock", instock);

		updateCartDisplay();
	});

	//fonction pour le bouton vider panier et mise a jour du panier
	$("#clear-cart").click(function () {
		cartItems = [];
		updateCartDisplay();
	});

	//fonction pour le bouton d'ajout de service au panier et mise a jour du panier
	$("#add-service-btn").click(function () {
	//recuperation de l'id, du nom et du prix du service a ajouter au panier
		let selectedServiceId = $("#select_service").val();
		let selectedServiceName = $("#select_service option:selected").text();
		let selectedServicePrice;
		selectedServicePrice = parseFloat($("#select_service option:selected").data("price"));

		//si le service n'est pas selectionné on affiche un toast d'erreur 
		if (!selectedServiceId || isNaN(selectedServicePrice) || selectedServicePrice <= 0) {
			ShowToast("Erreur", "Veuillez sélectionner un service.", "bg-danger");
			return;
		}

		//si le service existe deja dans le panier on met a jour la quantité du service et on met a jour le panier
		let existingService = cartItems.find(item => item.id === selectedServiceId);
		if (existingService) {
			existingService.quantity += 1;

		//sinon on ajoute le service au panier et on met a jour le panier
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
	//-----------------End Cart----------------
	//-----------------Payment----------------

	//fonction pour le bouton de paiement et affichage de la modal de confirmation de paiement
	$("#pay-btn").click(function () {
	//verification si le panier est vide, si le client est selectionné et si le mode de paiement est selectionné avant de proceder au paiement sinon on affiche un toast d'erreur
		if (cartItems.length === 0) {
			ShowToast("Erreur", "Votre panier est vide. Ajoutez des produits ou des services avant de payer.", "bg-danger");
			return;
		}
		if ($("#id_selected_customer_id").val() === "") {
			ShowToast("Erreur", "Veuillez sélectionner un client avant de payer.", "bg-danger");
			return;
		}
		if ($("#payment-method").val() === "") {
			ShowToast("Erreur", "Veuillez sélectionner un mode de paiement.", "bg-danger");
			return;
		}
		$("#paymentConfirmationModal").modal("show");
	});

	//fonction pour le bouton de confirmation de paiement et affichage de la modal d'impression de la facture si le paiement a bien été confirmé et que l'utilisateur a cliqué sur le bouton 
	//afin de proceder a l'impression de la facture  
	$("#confirm-payment").click(function () {

		//recuperation des informations du panier, du total du panier, du total de reduction, du mode de paiement, du solde des points et du solde des cartes-cadeaux utilisées
		let giftcardUsed = $("#gift-balance").text().replace("$", "").replace("-", "").trim().replace(" ", "");
		let pointsUsed = $("#points-balance").text().replace("$", "").replace("-", "").trim().replace(" ", "");
		let dataToSend = {
			cartTotal: $(".cart-pretotal").text().replace("$", ""),
			subtotal: $(".cart-subtotal").text().replace("$", ""),
			userID: parseInt($("#id_selected_customer_id").val()),
			tps: $(".cart-tps").text().replace("$", ""),
			tvq: $(".cart-tvq").text().replace("$", ""),
			totalDiscount: parseFloat(document.getElementById("total-balance").textContent.replace("(", "").replace(")", "")) || 0,
			location: "En boutique",
			paymentMethod: $("#payment-method").val(),
			status: "Complété",
			cartItems: cartItems,
			pointsUsed: pointsUsed,
			giftcardUsed: giftcardUsed || 0,
			giftcardCode: $("#giftcard-code-input").val(),
			pointsRatio: (parseFloat($("#points-ratio").val())) || 0,
		};

		//envoie des informations du panier par ajax a la vue create_invoice pour la creation de la facture et tout les changements necessaires dans la BD
		$.ajax({
			url: "/caisse/create_invoice/",
			type: "POST",
			contentType: "application/json",
			data: JSON.stringify(dataToSend),

			//si la requete reussi on affiche un toast de succes qui indique que la facture a été créée avec succes et on affiche la modal d'impression de la facture
			success: function (response) {            
				$("#invoice_id").val(response.invoice_id);

				//si des cartes-cadeaux ont été achetées on affiche un message de succes avec les details des cartes-cadeaux achetées 
				if (response["giftcards"].length > 0) {                    
					let giftcardsDetails = response["giftcards"].map(function(giftcard, index) {                       
						return "Carte cadeau #" + (index + 1) + " - Valeur: $" + giftcard.giftcard_balance.toFixed(2) + ", Code: " + giftcard.giftcard_code;
					}).join("<br>"); 
                
					Swal.fire({
						title: "Cartes-cadeaux créées avec succès!",
						html: "Détails des cartes-cadeaux:<br>" + giftcardsDetails, 
						icon: "success",
						confirmButtonText: "OK",
						width: "600px",
						heightAuto: false,
						customClass: {
							popup: "swal2-popup",
							content: "swal2-content"
						},
					});
				}                  
				else
					$("#paymentConfirmationModal").modal("show");
			},
			//si la requete echoue on affiche un message d'erreur
			error: function (error) {
				ShowToast("Erreur", "Erreur lors de la création de la facture.", "bg-danger");
			}
		});

		//fermeture de la modal de confirmation de paiement et affichage de la modal d'impression de la facture       
		$("#paymentConfirmationModal").modal("hide");      
		$("#printInvoiceModal").modal("show");       
	});

	//fonction pour le bouton d'impression de la facture 
	$("#print_invoice_confirm").click(function () {
	//recuperation de l'id de la facture et ouverture de la page d'impression de la facture dans un nouvel onglet si l'utilisateur a cliqué sur le bouton confirmant l'impression de la facture
		let invoiceId = $("#invoice_id").val();

		if (invoiceId) {
			let printURL = "/caisse/print_invoice/" + invoiceId;
			window.open(printURL, "_blank");
			location.reload();
		}
	});



	//on recharge la page lors de la fermeture de la modal d'impression de la facture afin de reinitialiser les champs du formulaire et le panier
	$("#printInvoiceModal").on("hidden.bs.modal", function (e) {
		location.reload();
	});

	//-----------------End Payment----------------
	//-----------------Lock Register----------------

	//recuperation de la valeur de la variable isLocked dans le localstorage afin de verifier si la caisse est verrouillée
	let isLocked = localStorage.getItem("isLocked") === "true";

	//si la caisse est islocked est "true" on affiche la modal de verrouillage
	if (isLocked) {
		//initialisation et affichage de la modal de verrouillage en desactivant le clavier et le click en dehors de la modal afin d'empecher la fermeture de la modal
		$("#pinlockModal").modal({
			backdrop: "static",
			keyboard: false
		});
		$("#pinlockModal").modal("show");
	}
});

//fonction pour le bouton de verrouillage de la caisse et affichage de la modal de verrouillage
$("#lockButton").click(function () {

	//on met la variable isLocked a "true" dans le localstorage et on affiche la modal de verrouillage en desactivant le clavier et le click en dehors de la modal 
	//afin d'empecher la fermeture de la modal
	localStorage.setItem("isLocked", "true");
	$("#pinlockModal").modal({
		backdrop: "static",
		keyboard: false
	});
	$("#pinlockModal").modal("show");
});

//-----------------End Lock Register----------------


//-------------Other----------------
//fonction pour le bouton de reinisialisation de tout le panier et de la page
$("#reset-btn").click(function () {
	location.reload();
});
//-----------------End Other----------------












