function sendSOS() {
    const name = document.getElementById("name").value;

    if (!name) {
        alert("Please enter your name");
        return;
    }

    navigator.geolocation.getCurrentPosition(position => {
        fetch("/sos", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                latitude: position.coords.latitude,
                longitude: position.coords.longitude
            })
        })
        .then(res => res.json())
        .then(data => {
            document.getElementById("status").innerText =
                "🚨 SOS Alert Sent Successfully!";
        });
    });
}
