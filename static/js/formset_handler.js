document.addEventListener('DOMContentLoaded', function() {
    const addFormBtn = document.getElementById('add-form');
    const totalForms = document.getElementById('id_lines-TOTAL_FORMS');
    const container = document.getElementById('formset-container');
    const emptyForm = document.getElementById('empty-form');

    function calculateGrandTotal() {
        let grandTotal = 0;
        const rows = document.querySelectorAll('.form-row');

        rows.forEach(row => {
            const qtyInput = row.querySelector('input[name$="-quantity"]');
            const priceInput = row.querySelector('input[name$="-price"]');

            if (qtyInput && priceInput) {
                const qty = parseFloat(qtyInput.value) || 0;
                const price = parseFloat(priceInput.value) || 0;
                grandTotal += qty * price;
            }
        });

        const totalDisplay = document.getElementById('total-amount-display');
        if (totalDisplay) {
            totalDisplay.innerText = grandTotal.toFixed(2) + ' PLN';
        }
    }

    if (addFormBtn) {
        addFormBtn.addEventListener('click', function(e) {
            e.preventDefault();
            const currentFormCount = parseInt(totalForms.value);
            const newForm = emptyForm.querySelector('.form-row').cloneNode(true);
            const formRegex = new RegExp('__prefix__', 'g');
            newForm.innerHTML = newForm.innerHTML.replace(formRegex, currentFormCount);
            container.appendChild(newForm);
            totalForms.setAttribute('value', currentFormCount + 1);
        });
    }

    if (container) {
        container.addEventListener('input', function(e) {
            const target = e.target;

            if (target.name.endsWith('-product')) {
                const productId = target.value;
                const priceFieldId = target.id.replace('-product', '-price');
                const priceField = document.getElementById(priceFieldId);

                if (productId) {
                    fetch(`/ajax/get-product-price/?id=${productId}`)
                        .then(response => response.json())
                        .then(data => {
                            if(priceField) priceField.value = data.price;
                            calculateGrandTotal();
                        });
                }
            }

            if (target.name.endsWith('-quantity') || target.name.endsWith('-price')) {
                calculateGrandTotal();
            }
        });
    }
});