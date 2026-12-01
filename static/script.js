const coffeeList = document.getElementById("coffeeList");

async function loadCoffees() {
    try {
        const response = await fetch("/api/coffees");
        const coffees = await response.json();

        coffeeList.innerHTML = "";

        coffees.forEach(coffee => {
            const card = document.createElement("div");
            card.className = "coffee-card";

            card.innerHTML = `
                <div class="coffee-icon">☕</div>
                <h3>${coffee.name}</h3>
                <p>${coffee.description}</p>
                <div class="vote-count">
                    ⭐ Votes: <span id="votes-${coffee.id}">${coffee.votes}</span>
                </div>
                <button class="vote-btn" onclick="voteCoffee(${coffee.id}, this)">
                    ❤️ Vote
                </button>
            `;

            coffeeList.appendChild(card);
        });

    } catch (error) {
        coffeeList.textContent = "Unable to load coffees. Please refresh.";
    }
}

async function voteCoffee(coffeeId, button) {
    button.disabled = true;

    try {
        const response = await fetch(`/api/vote/${coffeeId}`, {
            method: "POST"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Voting failed");
        }

        document.getElementById(`votes-${coffeeId}`).textContent = result.votes;

    } catch (error) {
        alert(error.message);
    } finally {
        button.disabled = false;
    }
}

loadCoffees();