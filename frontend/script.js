async function analyze() {
    const data = {
        age: document.getElementById("age").value,
        salary: document.getElementById("salary").value,
        expenses: document.getElementById("expenses").value,
        savings: document.getElementById("savings").value,
        debt: document.getElementById("debt").value
    }

    const res = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })

    const result = await res.json()

    document.getElementById("result").innerText =
        "Score: " + result.money_health_score +
        "\nStatus: " + result.status +
        "\nSIP: " + result.sip_recommendation
}