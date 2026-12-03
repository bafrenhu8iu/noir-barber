
const form = document.getElementById("bookingForm");
const message = document.getElementById("formMessage");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const data = {
        name: document.getElementById("clientName").value,
        phone: document.getElementById("clientPhone").value,
        service: document.getElementById("serviceType").value
    };

    message.textContent = "Отправляем заявку...";

    try {
        const response = await fetch("/api/order", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Ошибка отправки");
        }

        message.textContent = "Заявка отправлена! Мы скоро свяжемся с вами.";
        form.reset();

    } catch (error) {
        message.textContent = error.message;
    }
});
