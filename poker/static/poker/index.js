const socket = new WebSocket(
  window.location.hostname === "localhost"
    ? "ws://localhost:8000/ws/index/"
    : "wss://mbtascrumpoker.onrender.com/ws/index/"
);

socket.onmessage = function(event) {
    console.log("server: " + event.data);
}

document.getElementById("entry").addEventListener("submit", function (event) {
    const userName = document.getElementById("user_name").value;
    const roomName = document.getElementById("room_name").value;

    const action = event.submitter.value;

    socket.send(JSON.stringify({
        "message": roomName,
        "sender": userName,
        "message_type": "enter"
    }));
});
