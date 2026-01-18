function inspectPayload() {
    const payload = document.getElementById("payload").value;

    fetch("/inspect", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ payload })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("allowed").innerText = data.allowed;
        document.getElementById("blocked").innerText = data.blocked;

        const logs = document.getElementById("logs");
        logs.innerHTML = "";

        data.logs.forEach(log => {
            logs.innerHTML += `
                <tr>
                    <td>${log.payload}</td>
                    <td class="${log.decision}">${log.decision}</td>
                    <td>${log.alerts}</td>
                </tr>
            `;
        });
    });
}
