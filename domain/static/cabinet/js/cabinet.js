    const modal = document.getElementById("passwordModal");
    const openBtn = document.getElementById("openChangePassword");
    const closeBtn = document.getElementById("closePasswordModal");

    openBtn.onclick = () => modal.style.display = "flex";
    closeBtn.onclick = () => modal.style.display = "none";

    window.onclick = e => {
        if (e.target === modal) modal.style.display = "none";
    }