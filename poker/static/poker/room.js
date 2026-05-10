const roomSlug = document.getElementById("room-slug").textContent.trim();
const socket = new WebSocket(`ws://${window.location.host}/ws/${roomSlug}/`)

console.log(socket)

socket.onmessage = function(e) {
    console.log("server: " + e.data);
};

socket.onopen = function(e) {
    socket.send(JSON.stringify({
        "message": "hello from js client",
        "sender": "js client"
    }));
};
