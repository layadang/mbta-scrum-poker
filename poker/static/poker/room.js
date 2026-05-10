const roomSlug = document.getElementById("room-slug").textContent.trim();
const userName = document.getElementById("user-name").textContent.trim();
const socket = new WebSocket(`ws://${window.location.host}/ws/${roomSlug}/`)

console.log(socket)

const voteButtons = document.querySelectorAll("button[id^=vote-button]");

socket.onmessage = function(event) {
    console.log("server: " + event.data);

    const data = JSON.parse(event.data);

    const sender = data.sender;
    const message = data.message;
    const messageType = data.message_type;

    if (messageType == "vote") {
        const voteBox = document.getElementById("vote-data-box");
        //  Update vote
        const voteValueElement = document.getElementById(`vote-data-card-${sender}`);
        if (voteValueElement == null) {
            console.log("missing vote card for " + sender);

            const newVoteCard = document.createElement("div");
            newVoteCard.className = "vote-data-card";
            newVoteCard.id = `vote-data-card-${sender}`
            newVoteCard.innerHTML = `
                <p>
                    ${sender}: <span class="vote-value">${message}</span>
                </p>
            `;
            voteBox.append(newVoteCard);
        } else {
            const voteValue = voteValueElement.querySelector("span");
            voteValue.textContent = message;
        };
    };

};

voteButtons.forEach(voteButton => {
    voteButton.addEventListener("click", (event) => {
        const voteValue = event.target.textContent;
        socket.send(JSON.stringify({
            "message": voteValue,
            "sender": userName,
            "message_type": "vote"
    }));
    });
});

socket.onclose = (event) => {
    console.log("Connection closed", event.code, event.reason);
};
