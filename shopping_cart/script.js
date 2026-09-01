const buttons = document.querySelectorAll(".product button");

let cart = {};

buttons.forEach(function(button) {

    button.addEventListener("click", function() {

        const product = button.parentElement;

        const fruitName = product.querySelector("h2").textContent;
        const priceText = product.querySelector("p").textContent;
        const price = Number(priceText.replace("₹", ""));

        if (cart[fruitName]) {
            cart[fruitName].quantity++;
        } else {
            cart[fruitName] = {
                price: price,
                quantity: 1
            };
        }

        updateCart();
        //console.log(fruitName + " added to cart!");

    });

});

function updateCart() {
    const cartItems = document.getElementById("cart-items");

    cartItems.innerHTML = "";

    let totalItems = 0;
    let totalPrice = 0;

    for(let fruit in cart) {
        const item = cart[fruit];

        const itemTotal =item.price * item.quantity;
        totalItems = totalItems + item.quantity;
        totalPrice = totalPrice + itemTotal;

        const itemElement = document.createElement("p");

        itemElement.textContent =
        fruit + "x" + item.quantity + " = ₹" + itemTotal;

        cartItems.appendChild(itemElement);
    }

    document.getElementById("total-items").textContent = totalItems;

    document.getElementById("total-price").textContent = totalPrice;

    document.getElementById("cart-count").textContent = totalItems;

}