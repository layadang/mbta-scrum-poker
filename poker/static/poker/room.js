console.log("hello world")

const socket = new WebSocket(`ws://${window.location.host}/ws/sample/`)

socket.onmessage = function(e) {
    console.log("server:" + e.data);
};

socket.onopen = function(e) {
    socket.send(JSON.stringify({
        "message": "hello from js client",
        "sender": "js client"
    }));
};
