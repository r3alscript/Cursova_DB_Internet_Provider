function openContractModal() {
    document.getElementById("contractModal").classList.add("active");
}

function closeContractModal() {
    document.getElementById("contractModal").classList.remove("active");
}

function openTicketModal(contractId) {
    document.getElementById("ticketContractId").value = contractId;
    document.getElementById("ticketModal").classList.add("active");
}

function closeTicketModal() {
    document.getElementById("ticketModal").classList.remove("active");
}

function openDeleteTicketModal(ticketId) {
    document.getElementById("deleteTicketId").value = ticketId;
    document.getElementById("deleteTicketModal").classList.add("active");
}

function closeDeleteTicketModal() {
    document.getElementById("deleteTicketModal").classList.remove("active");
}

function openEditTicketModal(ticketId, topic, text) {
    document.getElementById("editTicketId").value = ticketId;
    document.getElementById("editTicketTopic").value = topic;
    document.getElementById("editTicketText").value = text;
    document.getElementById("editTicketModal").classList.add("active");
}

function closeEditTicketModal() {
    document.getElementById("editTicketModal").classList.remove("active");
}

document.addEventListener("click", function (e) {
    if (e.target.classList.contains("modal-overlay")) {
        e.target.classList.remove("active");
    }
});
