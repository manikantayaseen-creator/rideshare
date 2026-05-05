import { io } from "socket.io-client";
import { useEffect, useState } from "react";

const socket = io("http://localhost:5000");

function Chat({ rideId }) {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);

  useEffect(() => {
    socket.emit("join_room", rideId);

    socket.on("receive_message", (data) => {
      setChat((prev) => [...prev, data]);
    });
  }, [rideId]);

  const sendMessage = () => {
    socket.emit("send_message", {
      ride_id: rideId,
      message: message,
    });
    setMessage(""); // Optional: clear message after sending
  };

  return (
    <div>
      <h3>Chat</h3>

      {chat.map((msg, i) => (
        <p key={i}>{msg.message}</p>
      ))}

      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <button onClick={sendMessage}>Send</button>
    </div>
  );
}

export default Chat;
