const roomSlug = document.getElementById("room-slug").textContent.trim();
const userName = document.getElementById("user-name").textContent.trim();
const socket = new WebSocket(`ws://${window.location.host}/ws/${roomSlug}/`)

console.log(socket)

const voteButtons = document.querySelectorAll("button[id^=vote-button]");

socket.onmessage = function(e) {
    console.log("server: " + e.data);
};

voteButtons.forEach(voteButton => {
    voteButton.addEventListener("click", (event) => {
        const voteValue = event.target.textContent;
        socket.send(JSON.stringify({
        "message": voteValue,
        "sender": userName
    }));
    });
});
