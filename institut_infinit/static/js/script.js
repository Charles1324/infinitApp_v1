//Validation filtre prix entrer
document.getElementById("price_filter_enter").addEventListener("beforeinput", function(event)
{
    if(event.data != null)
    {
        if(!event.data.match(/\d/gm))
        {
            event.preventDefault();
        }
    }
});


document.addEventListener('DOMContentLoaded', function ()
{
    // Recherche de produits dans la page admin/products
    let productSearchBox = document.getElementById('productSearchBox');

    if (productSearchBox) {
        productSearchBox.addEventListener('input', function () {
            let searchQuery = this.value.toLowerCase();
            let rows = document.querySelectorAll('#products a');
            console.log(searchQuery)
            rows.forEach(function (row) {
                let productName = row.getAttribute("data-name").toLowerCase();
                let match = productName.includes(searchQuery);
                row.style.display = match ? '' : 'none';
                console.log(row + match)
            });
        });
    }

    // Filtre pour les catégorie
    let categoryCheckboxes = document.querySelectorAll("#cat_filter input[type='checkbox']");
    let supplierCheckboxes = document.querySelectorAll("#sup_filter input[type='checkbox']");
    let avalaibleCheckboxes = document.querySelectorAll("#avlb_filter input[type='checkbox']");
    let priceRadioBtn = document.getElementsByName("sortBy");

    let minPriceFilter = document.getElementById('min_price_filter');
    let maxPriceFilter = document.getElementById('max_price_filter');
    
    let products = document.getElementById("products").children;
    let initialProducts = Array.from(document.getElementById("products").children);


    
    // Événements de changement pour les catégories
    categoryCheckboxes.forEach(function (checkbox)
    {
        checkbox.addEventListener("change", updateFilters);
    });

    // Événements de changement pour les suppliers
    supplierCheckboxes.forEach(function (checkbox)
    {
        checkbox.addEventListener("change", updateFilters);
    });

    priceRadioBtn.forEach(function (radioButton)
    {
        radioButton.addEventListener("change", updateFilters);
    });

    avalaibleCheckboxes.forEach(function (checkbox)
    {
        checkbox.addEventListener("change", updateFilters);
    });

    minPriceFilter.addEventListener("change", updateFilters);
    maxPriceFilter.addEventListener("change", updateFilters);
    

    function updateFilters()
    {

        let productNoFilter = initialProducts;

        let selectedSupplier = selectCheckbox(supplierCheckboxes);
        let selectedCategories = selectCheckbox(categoryCheckboxes);
        let selectPriceFilterRadio = selectPriceFilterRadioBtn();
        let selectAvalaible = selectCheckbox(avalaibleCheckboxes);

        let minPriceEnter = parseFloat(minPriceFilter.value);
        let maxPriceEnter = parseFloat(maxPriceFilter.value);

        if (minPriceEnter > maxPriceEnter)
        {
            maxPriceEnter = "";
            maxPriceFilter.value = "";
        }

        console.log(maxPriceEnter + minPriceEnter);

        // Crée un tableau avec les produits qui doivent être afficher selon le ou les suppliers sélectionner
        let productsSupFilter = filterProducts(productNoFilter, selectedSupplier, "data-supplier");

        // Crée un tableau avec les produits filtrer avec les suppliers qui doivent être afficher selon le ou les catégories sélectionner
        let productsCatFilter = filterProducts(productsSupFilter, selectedCategories, "data-category");

        let productsAvalaible = filterProducts(productsCatFilter, selectAvalaible, "data-stock")

        // Tri les produits par ordre de prix
        let productsPriceRadioFilter = filterProductsByPrice(productsAvalaible, selectPriceFilterRadio);

        let productsPriceRangeFilter = filterProductsByRange(productsPriceRadioFilter, minPriceEnter, maxPriceEnter);


        // Masque ou affiche les produits selon les filtre sélectionner
        updateProductStyles(products, productsPriceRangeFilter);
    }

    function updateDOM(productsArray)
    {
        // Sélectionnez le conteneur parent des produits dans le DOM
        let productsContainer = document.getElementById("products");
    
        // Supprimez tous les produits du conteneur
        productsContainer.innerHTML = '';
    
        // Ajoutez les produits triés au conteneur
        productsArray.forEach(function(product)
        {
            productsContainer.appendChild(product);
        });
    }

    function selectPriceFilterRadioBtn()
    {
        var selectPriceFilter = null;
        var priceRadioBtn = document.getElementsByName("sortBy");
    
        priceRadioBtn.forEach(function (radioButton)
        {
            if (radioButton.checked)
            {
                selectPriceFilter = radioButton.value;
            }
        });
    
        return selectPriceFilter;
    }
    
    function filterProducts(products, selectedCheckbox, dataAtt)
    {
        let filteredProducts = [];
    
        for (let i = 0; i < products.length; i++)
        {
            let product = products[i];
            let productDataAtt = product.getAttribute(dataAtt);
            let dataMatch = selectedCheckbox.length === 0 || selectedCheckbox.includes(productDataAtt);
    
            if (dataMatch)
            {
                filteredProducts.push(product);
            }
        }
    
        return filteredProducts;
    }

    function filterProductsByPrice(products, priceFilter)
    {
        let productsOrderByPrice = products;

        if(priceFilter === "lowToHigh")
        {
            productsOrderByPrice.sort(function(a, b)
            {
                let priceA = parseFloat(a.getAttribute("data-price"));
                let priceB = parseFloat(b.getAttribute("data-price"));
                return priceA - priceB;
            });
        }
        else if (priceFilter === "highToLow")
        {
            productsOrderByPrice.sort(function(a, b)
            {
                let priceA = parseFloat(a.getAttribute("data-price"));
                let priceB = parseFloat(b.getAttribute("data-price"));
                return priceB - priceA;
            });
        }

        return productsOrderByPrice;
    }

    function filterProductsByRange(products, minPrice, maxPrice)
    {
        let filteredProductsByRange = [];

        for (let i = 0; i < products.length; i++)
        {
            let product = products[i];
            let productPrice = parseFloat(product.getAttribute("data-price"));
            
            if (minPrice && maxPrice)
            {
                if (productPrice >= minPrice && productPrice <= maxPrice)
                {
                    filteredProductsByRange.push(product);
                }
            }
            else if (minPrice || maxPrice)
            {
                if (productPrice >= minPrice)
                {
                    filteredProductsByRange.push(product)
                }

                if (productPrice <= maxPrice)
                {
                    filteredProductsByRange.push(product)
                }
            }
            else
            {
                filteredProductsByRange.push(product)
            }
        }

        return filteredProductsByRange;
    }
    
    function updateProductStyles(products, visibleProducts)
    {
        updateDOM(visibleProducts);
        for (let i = 0; i < products.length; i++)
        {
            let product = products[i];
            let visible = visibleProducts.includes(product);
    
            product.style.display = visible ? "block" : "none";
        }

    }
    
    function selectCheckbox(checkboxArray)
    {
        let selectedCheckbox = Array.from(checkboxArray)
            .filter(function (checkbox)
            {
                return checkbox.checked;
            })
            .map(function (checkbox)
            {
                return checkbox.value;
            });

        console.log(selectCheckbox)
    
        return selectedCheckbox;
    }
});


