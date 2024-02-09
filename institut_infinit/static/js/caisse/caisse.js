

$(document).ready(function() {
    $(".autocomplete-customer").autocomplete({
        source: function(request, response) {
            $.getJSON("/caisse/search_customer/", { term: request.term }, function(data) {
                
                response(data);
            });
        },
        minLength: 3,
        select: function(event, ui) {
            $("#id_search_customer").val(ui.item.label);            
            $('#id_first_name').val(ui.item.first_name);
            $('#id_last_name').val(ui.item.last_name);
            $('#id_email').val(ui.item.email);
            $('#id_phone').val(ui.item.phone);
            $('#id_total_credits').val(ui.item.total_credits);
            return false; 
        }
    });
}
);

$(document).ready(function() {
    $(".autocomplete-service").autocomplete({
        source: function(request, response) {
            $.getJSON("/caisse/search_service/", { term: request.term }, function(data) {
                response(data);
            });
        },
        minLength: 3,
        select: function(event, ui) {
            $("#id_search_service").val(ui.item.label);
            $('#id_serv_name').val(ui.item.serv_name);
            $('#id_serv_price').val(ui.item.serv_price);
            return false;
        }
    });
}
);