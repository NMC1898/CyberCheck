/* ================================
   PASSWORD GENERATOR
   ================================ */

// Find the elements
const lengthInput = document.querySelector("#length");
const increaseLength = document.querySelector("#increase-length");
const decreaseLength = document.querySelector("#decrease-length");
const generateButton = document.querySelector("#generate-password");
const generatedPassword = document.querySelector("#generated-password");
const copyButton = document.querySelector("#copy-password");


// Increase password length

increaseLength.addEventListener("click", function () {

    let length = Number(lengthInput.value);

    if (length < 64) {
        lengthInput.value = length + 1;
    }

});


// Decrease password length

decreaseLength.addEventListener("click", function () {

    let length = Number(lengthInput.value);

    if (length > 8) {
        lengthInput.value = length - 1;
    }

});


// Generate password

generateButton.addEventListener("click", function () {

    // Get the requested password length
    const length = Number(lengthInput.value);

    // Characters available for the password
    const characters =
        "abcdefghijklmnopqrstuvwxyz" +
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ" +
        "0123456789" +
        "!@#$%^&*()_+-=[]{}|;:,.<>?";

    // Start with an empty password
    let password = "";

    // Generate each character
    for (let i = 0; i < length; i++) {

        const randomNumber =
            crypto.getRandomValues(new Uint32Array(1))[0];

        const randomIndex =
            randomNumber % characters.length;

        password += characters[randomIndex];
    }

    // Display the password
    generatedPassword.textContent = password;

    fetch("/activity", {
    method: "POST",
    headers: {
        "Content-Type": "application/x-www-form-urlencoded"
    },
    body: "tool=Password%20Generator"
});

});

copyButton.addEventListener("click", function () {

    const password = generatedPassword.textContent;

    navigator.clipboard.writeText(password);

    copyButton.textContent = "Copied!";

    setTimeout(function () {
        copyButton.textContent = "Copy";
    }, 1500);

});
