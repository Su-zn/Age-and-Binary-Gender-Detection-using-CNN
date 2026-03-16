document.addEventListener("DOMContentLoaded", function() {
    const uploadedImage = document.getElementById("uploadedImage");

    if (uploadedImage) {
        function resizeImage() {
            const containerWidth = document.querySelector(".image-container").offsetWidth;
            uploadedImage.style.width = containerWidth + "px";
            uploadedImage.style.height = "auto";
        }

        // Initial resize
        resizeImage();

        // Resize on window resize
        window.addEventListener("resize", resizeImage);
    }

    const uploadButton = document.getElementById("uploadButton");
    if (uploadButton) {
        uploadButton.addEventListener("click", function() {
            window.location.href = this.getAttribute("data-url");
        });
    }
});
