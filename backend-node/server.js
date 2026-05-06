const express = require("express");
const http = require("http");
const { Server } = require("socket.io");
const cors = require("cors");

const app = express();
app.use(cors());

const server = http.createServer(app);

const io = new Server(server, {
  cors: {
    origin: "*",
  },
});
app.get("/", (req, res) => {
  res.send("Socket server running");
});
// store users in rooms
io.on("connection", (socket) => {
  console.log("User connected:", socket.id);

  // join ride room
  socket.on("join_room", (ride_id) => {
    socket.join(ride_id);
  });

  // send message
  socket.on("send_message", (data) => {
    io.to(data.ride_id).emit("receive_message", data);
  });

  socket.on("disconnect", () => {
    console.log("User disconnected");
  });
});

const PORT = process.env.PORT || 5000;
server.listen(PORT, () => {
  console.log(`Chat server running on port ${PORT}`);
});
