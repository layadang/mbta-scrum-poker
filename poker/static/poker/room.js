const roomSlug = document.getElementById("room-slug")?.textContent?.trim();
const roomMode = document.getElementById("room-mode")?.textContent?.trim();
const userName = document.getElementById("user-name")?.textContent?.trim();

const socket = new WebSocket(
    ["localhost", "127.0.0.1"].includes(window.location.hostname)
    ? `ws://localhost:8000/ws/room/${roomSlug}/`
    : `wss://mbtascrumpoker.onrender.com/ws/room/${roomSlug}/`
);

function sendSocketMessage(payload) {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify(payload));
    } else {
        console.warn("WebSocket is not open.", socket.readyState);
    }
}

socket.onmessage = function(event) {
    const data = JSON.parse(event.data);

    const sender = data.sender;
    const message = data.message;
    const messageType = data.message_type;

    if (messageType == "enter") {
        const voteBox = document.getElementById("vote-data-box");
        // Create vote card
        const voteValueElement = document.getElementById(`vote-data-card-${sender}`);
        if (voteValueElement == null) {
            const newVoteCard = document.createElement("div");
            newVoteCard.className = "vote-data-card";
            newVoteCard.id = `vote-data-card-${sender}`
            if (roomMode == "spectate") {
            newVoteCard.innerHTML = `
                <div class="vote-data-content">
                    <p>
                        ${sender} <span class="vote-value"></span>
                    </p>
                </div>
            `;
            } else {
            newVoteCard.innerHTML = `
                <div class="vote-data-content">
                <p>
                    ${sender}<br /><span class="vote-value"></span>
                </p><button class="kick-button" id="{{ vote.user_name }}"type="button">X</button>
                </div>
            `;
            }

            voteBox.append(newVoteCard);
        };
    };

    if (messageType == "exit") {
        const voteBox = document.getElementById("vote-data-box");
        // Delete vote card
        const voteValueElement = document.getElementById(`vote-data-card-${sender}`);
        if (voteValueElement) {
            voteValueElement.remove();
        };
    };

    if (messageType == "vote") {
        const isRevealed = data.is_revealed;
        const voteBox = document.getElementById("vote-data-box");
        //  Update vote
        const voteValueElement = document.getElementById(`vote-data-card-${sender}`);
        if (voteValueElement == null) {
            const newVoteCard = document.createElement("div");
            newVoteCard.className = "vote-data-card vote-data-active";
            newVoteCard.id = `vote-data-card-${sender}`
            let voteCardHtml = "";
            if (isRevealed) {
                const voteCardHtml = `
                <div class="vote-data-content">
                    <p>
                        ${sender} <span class="vote-value">${message ? message : ""}</span>
                    </p>
                </div>
            `;
            } else {
                const voteCardHtml = `
                <div class="vote-data-content">
                    <p>
                        ${sender} <span class="vote-value-hidden"></span>
                    </p>
                </div>
            `;
            }
            newVoteCard.innerHTML = voteCardHtml;
            voteBox.append(newVoteCard);
        } else {
            voteValueElement.classList.add("vote-data-active");
            const voteValue = voteValueElement.querySelector("span");
            if (isRevealed) {
                voteValue.textContent = message;
            } else {
                voteValue.textContent = "";
                voteValue.className = "vote-value-hidden";
            }
        };
    };

    if (messageType == "reveal") {
        const votes = data.votes;
        if (message) {
            // is revealed
            Object.entries(votes).forEach(([user, value]) => {
                const card = document.getElementById(`vote-data-card-${user}`);
                if (!card) return;
                const voteSpan = card.querySelector("span");

                voteSpan.textContent = value ? value : "";
                voteSpan.className = "vote-value";
                card.classList.remove("vote-data-active");
            });

        } else {
            // hide all votes
            const voteValues = document.querySelectorAll(".vote-data-content span");

            voteValues.forEach(voteValue => {
                voteValue.textContent = "";
                voteValue.className = "vote-value-hidden";
            });
        }
    }

    if (messageType == "reset") {
        const voteValues = document.querySelectorAll(".vote-data-content span");
        voteValues.forEach(voteValue => {
                voteValue.textContent = "";
                voteValue.className = "vote-value-hidden";
            });
    };

    if (messageType == "kick") {
        const voteBox = document.getElementById("vote-data-box");
        const toKick = data.to_kick;
        // Delete vote card
        const voteValueElement = document.getElementById(`vote-data-card-${toKick}`);
            if (voteValueElement) {
                voteValueElement.remove();
            };
        };
};

const voteButtons = document.querySelectorAll("button[id^=vote-button]");

voteButtons.forEach(voteButton => {
    voteButton.addEventListener("click", (event) => {
        voteButtons.forEach(btn => btn.classList.remove("selected"));
        voteButton.classList.add("selected");
        const voteValue = event.target.textContent;
        sendSocketMessage({
            "message": voteValue,
            "sender": userName,
            "message_type": "vote"
        });
    });
});

const exitButton = document.getElementById("exit-button")
exitButton.addEventListener("click", (event) => {
    sendSocketMessage({
        "message": roomSlug,
        "sender": userName,
        "message_type": "exit"
    });
});

const revealButton = document.getElementById("reveal-button")
revealButton?.addEventListener("click", (event) => {
    sendSocketMessage({
        "message": roomSlug,
        "sender": userName,
        "message_type": "reveal"
    });
});

const resetButton = document.getElementById("reset-button")
resetButton?.addEventListener("click", (event) => {
    sendSocketMessage({
        "message": roomSlug,
        "sender": userName,
        "message_type": "reset"
    });
});

const kickButtons = document.querySelectorAll(".kick-button")
kickButtons.forEach(kickButton => {
    kickButton.addEventListener("click", (event) => {
        sendSocketMessage({
            "message": roomSlug,
            "sender": userName,
            "to_kick": kickButton.id,
            "message_type": "kick"
        });
    });
})


socket.onclose = (event) => {
    console.log("Connection closed", event.code, event.reason);
};
