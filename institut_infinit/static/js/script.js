// Filtre pour les catégorie
document.addEventListener('DOMContentLoaded', function () {
    var categoryCheckboxes = document.querySelectorAll('#cat_filter input[type="checkbox"]');
    var supplierCheckboxes = document.querySelectorAll('#sup_filter input[type="checkbox"]');

    //var minPriceFilter = document.getElementById('min_price_filter');
    //var maxPriceFilter = document.getElementById('max_price_filter');
    
    var priceFilter = document.getElementById('price_filter');
    var products = document.getElementById('products').children;

    priceFilter

    console.log("MIAM")

    // Événements de changement pour les catégories
    categoryCheckboxes.forEach(function (checkbox) {
        checkbox.addEventListener('change', updateCategoryFilters);
    });

    // Événements de changement pour les suppliers
    supplierCheckboxes.forEach(function (checkbox) {
        checkbox.addEventListener('change', updateSupplierFilters);
    });
    

    //minPriceFilter.addEventListener('change', updateFilters);
    //maxPriceFilter.addEventListener('change', updateFilters);

    // Fonction pour mettre à jour les filtres
    function updateCategoryFilters() {

        var selectedCategories = Array.from(categoryCheckboxes)
            .filter(function (checkbox) {
                return checkbox.checked;
            })
            .map(function (checkbox) {
                return checkbox.value;
            });


        showHideProductCheckbox(products, selectedCategories, "data-category");

        //var selectedPriceRange = priceFilter.value;
        //console.log(priceFilter)
    }

    // Fonction pour mettre à jour les filtres
    function updateSupplierFilters() {

        var selectedSupplier = Array.from(supplierCheckboxes)
        .filter(function (checkbox) {
            return checkbox.checked;
        })
        .map(function (checkbox) {
            return checkbox.value;
        });

        showHideProductCheckbox(products, selectedSupplier, "data-supplier");

        //var selectedPriceRange = priceFilter.value;
        //console.log(priceFilter)
    }

    function showHideProductCheckbox (products, selectedCheckbox, dateAtt){
        // Parcourir tous les produits et les afficher ou les cacher en fonction des catégories sélectionner
        for (var i = 0; i < products.length; i++) {
            var product = products[i];
            var productDataAtt = product.getAttribute(dateAtt);

            var dataMatch = selectedCheckbox.length === 0 || selectedCheckbox.includes(productDataAtt);

            if (dataMatch) {
                product.style.display = 'block';
            } else {
                product.style.display = 'none';
            }
        }
    }

    // Fonction pour vérifier si le prix est dans la plage spécifiée
    function isPriceInRange(price, range) {
        var ranges = {
            '0-50': { min: 0, max: 50 },
            '51-100': { min: 51, max: 100 },
            // Ajoutez d'autres plages de prix au besoin
        };

        var selectedRange = ranges[range];
        return price >= selectedRange.min && price <= selectedRange.max;
    }
});