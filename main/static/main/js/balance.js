async function updateBalance() {
    try {
        const response = await fetch("/auth/api/balance/");
        if (!response.ok) return;

        const data = await response.json();
        let balanceEl = document.querySelector("#user-balance");

        if (balanceEl) {
            balanceEl.textContent = data.balance + "₴";
        }
    } catch (e) {
        console.error("Balance update failed:", e);
    }
}

setInterval(updateBalance, 10000);
updateBalance();

