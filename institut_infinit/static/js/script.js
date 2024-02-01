// Filtre pour les catégorie
document.addEventListener('DOMContentLoaded', function () {
    let categoryCheckboxes = document.querySelectorAll('#cat_filter input[type="checkbox"]');
    let supplierCheckboxes = document.querySelectorAll('#sup_filter input[type="checkbox"]');

    //var minPriceFilter = document.getElementById('min_price_filter');
    //var maxPriceFilter = document.getElementById('max_price_filter');
    
    let priceFilter = document.getElementById('price_filter');
    let products = document.getElementById('products').children;



    // Événements de changement pour les catégories
    categoryCheckboxes.forEach(function (checkbox) {
        checkbox.addEventListener('change', updateFilters);
    });

    // Événements de changement pour les suppliers
    supplierCheckboxes.forEach(function (checkbox) {
        checkbox.addEventListener('change', updateFilters);
    });
    

    //minPriceFilter.addEventListener('change', updateFilters);
    //maxPriceFilter.addEventListener('change', updateFilters);

    function updateFilters() {
        let selectedSupplier = selectCheckbox(supplierCheckboxes);
        let selectedCategories = selectCheckbox(categoryCheckboxes);

        // Crée un tableau avec les produits qui doivent être afficher selon le ou les suppliers sélectionner
        //(si aucun n'est sélectionner tout les produits sont visible)
        let productsSupFilter = filterProducts(products, selectedSupplier, "data-supplier");

        // Crée un tableau avec les produits filtrer avec les suppliers qui doivent être afficher selon le ou les catégories sélectionner
        //(si aucun n'est sélectionner tout les produits sont visible)
        let productsCatFilter = filterProducts(productsSupFilter, selectedCategories, "data-category");

        // Masque ou affiche les produits selon les filtre sélectionner
        updateProductStyles(products, productsCatFilter);
    }
    
    function filterProducts(products, selectedCheckbox, dataAtt) {
        let filteredProducts = [];
    
        for (let i = 0; i < products.length; i++) {
            let product = products[i];
            let productDataAtt = product.getAttribute(dataAtt);
            let dataMatch = selectedCheckbox.length === 0 || selectedCheckbox.includes(productDataAtt);
    
            if (dataMatch) {
                filteredProducts.push(product);
            }
        }
    
        return filteredProducts;
    }
    
    function updateProductStyles(products, visibleProducts) {
        for (let i = 0; i < products.length; i++) {
            let product = products[i];
            let visible = visibleProducts.includes(product);
    
            product.style.display = visible ? 'block' : 'none';
        }
    }
    
    function selectCheckbox(checkboxArray) {
        let selectedCheckbox = Array.from(checkboxArray)
            .filter(function (checkbox) {
                return checkbox.checked;
            })
            .map(function (checkbox) {
                return checkbox.value;
            });
    
        return selectedCheckbox;
    }

    // Fonction pour vérifier si le prix est dans la plage spécifiée
    function isPriceInRange(price, range) {
        let ranges = {
            '0-50': { min: 0, max: 50 },
            '51-100': { min: 51, max: 100 },
            // Ajoutez d'autres plages de prix au besoin
        };

        let selectedRange = ranges[range];
        return price >= selectedRange.min && price <= selectedRange.max;
    }
});