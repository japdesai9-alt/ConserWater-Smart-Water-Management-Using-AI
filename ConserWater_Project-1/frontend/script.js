function predict() {
    const data = {
        temperature: parseFloat(document.getElementById("temp").value),
        humidity: parseFloat(document.getElementById("humidity").value),
        soil_moisture: parseFloat(document.getElementById("soil").value)
    };

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerText =
            "💧 Water Required: " + data.water_required + " liters";
        loadHistory();
    });
}

function loadHistory() {
    fetch("http://127.0.0.1:5000/history")
    .then(res => res.json())
    .then(data => {
        const list = document.getElementById("history");
        list.innerHTML = "";

        data.forEach(item => {
            const li = document.createElement("li");
            li.innerText = `Temp: ${item[1]}, Water: ${item[4]}L`;
            list.appendChild(li);
        });
    });
}
