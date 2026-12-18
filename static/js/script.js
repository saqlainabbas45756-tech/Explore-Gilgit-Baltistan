// Mobile navigation
const menuToggle = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");

if (menuToggle && navLinks) {
    menuToggle.addEventListener("click", () => {
        const isOpen = navLinks.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", String(isOpen));
        menuToggle.textContent = isOpen ? "×" : "☰";
    });
}

// Live destination search on the Places page
const placeSearch = document.querySelector("#placeSearch");
const placeCards = document.querySelectorAll(".place-tile");
const noResults = document.querySelector("#noResults");

if (placeSearch) {
    placeSearch.addEventListener("input", () => {
        const query = placeSearch.value.trim().toLowerCase();
        let visibleCount = 0;

        placeCards.forEach((card) => {
            const matches = card.dataset.search.includes(query);
            card.hidden = !matches;
            if (matches) visibleCount++;
        });

        if (noResults) noResults.hidden = visibleCount !== 0;
    });
}
