const express = require('express');
const { WebSocketServer } = require('ws');
const http = require('http');

const app = express();
const server = http.createServer(app);
const wss = new WebSocketServer({ server });

// Serve static files from a 'public' directory
app.use(express.static('public'));

// When a client (like Python) sends a message, broadcast it to the HUD frontend
wss.on('connection', function connection(ws) {
  ws.on('message', function message(data) {
    wss.clients.forEach(function each(client) {
      if (client.readyState === 1) { // WebSocket.OPEN
        client.send(data.toString());
      }
    });
  });
});

server.listen(3000, () => {
  console.log('HUD Server running at http://localhost:3000');
});