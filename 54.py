from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List

app_DAAC = FastAPI()

active_connections_DAAC: List[WebSocket] = []

@app_DAAC.get("/")
async def get_DAAC():
    return """
    <!DOCTYPE html>
    <html>
        <head>
            <title>Chat DAAC en tiempo real</title>
        </head>
        <body>
            <h1>Chat DAAC en tiempo real con WebSockets</h1>
            <input type="text" id="mensaje_DAAC" placeholder="Escribe tu mensaje"/>
            <button onclick="enviarMensaje()">Enviar</button>
            <ul id="chat_DAAC"></ul>
            <script>
                var ws = new WebSocket("ws://localhost:8000/ws_DAAC");
                ws.onmessage = function(event) {
                    var chat = document.getElementById('chat_DAAC');
                    var li = document.createElement('li');
                    li.innerText = event.data;
                    chat.appendChild(li);
                };
                function enviarMensaje() {
                    var input = document.getElementById("mensaje_DAAC");
                    ws.send(input.value);
                    input.value = '';
                }
            </script>
        </body>
    </html>
    """

@app_DAAC.websocket("/ws_DAAC")
async def websocket_endpoint_DAAC(websocket: WebSocket):
    await websocket.accept()
    active_connections_DAAC.append(websocket)
    try:
        while True:
            data_DAAC = await websocket.receive_text()
            for connection_DAAC in active_connections_DAAC:
                await connection_DAAC.send_text(f"Mensaje DAAC: {data_DAAC}")
    except WebSocketDisconnect:
        active_connections_DAAC.remove(websocket)
        for connection_DAAC in active_connections_DAAC:
            await connection_DAAC.send_text("Un usuario DAAC se ha desconectado.")
