// Confirmation avant suppression avec modale personnalisée
document.addEventListener("DOMContentLoaded", () => {
    const deleteLinks = document.querySelectorAll("a[href^='/delete/']");

    deleteLinks.forEach(link => {
        link.addEventListener("click", (event) => {
            event.preventDefault();
            const href = link.getAttribute("href");
            showDeleteConfirm(href);
        });
    });
});

function showDeleteConfirm(href) {
    // Créer la modale
    const modal = document.createElement("div");
    modal.className = "delete-modal";
    modal.innerHTML = `
        <div class="delete-modal-content">
            <h2>Supprimer la tâche ?</h2>
            <p>Êtes-vous sûr de vouloir supprimer cette tâche ?</p>
            <div class="delete-modal-buttons">
                <button class="btn-cancel">Annuler</button>
                <button class="btn-delete">Supprimer</button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    const btnCancel = modal.querySelector(".btn-cancel");
    const btnDelete = modal.querySelector(".btn-delete");
    
    btnCancel.addEventListener("click", () => modal.remove());
    btnDelete.addEventListener("click", () => {
        window.location.href = href;
    });
    
    modal.addEventListener("click", (e) => {
        if (e.target === modal) modal.remove();
    });
}

// Animation d’apparition des tâches
document.addEventListener("DOMContentLoaded", () => {
    const items = document.querySelectorAll("li");
    items.forEach((item, index) => {
        item.style.opacity = 0;
        setTimeout(() => {
            item.style.transition = "1s";
            item.style.opacity = 1;
        }, index * 100);
    });
});

document.addEventListener("DOMContentLoaded", () => {
    const params = new URLSearchParams(window.location.search);

    if (params.get("added") === "1") {
        const msg = document.createElement("div");
        msg.textContent = "Tâche ajoutée avec succès !";
        msg.style.background = "#4CAF50";
        msg.style.color = "white";
        msg.style.padding = "10px";
        msg.style.margin = "10px 0";
        msg.style.borderRadius = "5px";

        document.body.prepend(msg);

        setTimeout(() => msg.remove(), 2000);
    }
});

console.log("JS chargé avec succès !");
