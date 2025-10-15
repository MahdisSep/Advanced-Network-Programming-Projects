# Network Chatbot (TCP/UDP)

## 🌟 Project Overview

This is a multi-client network chat application built using Python's `socket` library. It demonstrates fundamental concepts of network programming by utilizing both the **TCP** (Transmission Control Protocol) for stable, connection-oriented messaging and **UDP** (User Datagram Protocol) for simple, connectionless queries.

The application supports real-time public messaging and private one-to-one communication between connected clients.

## ✨ Key Features

  * **Dual Protocol Support (Hybrid Communication):**
      * **TCP:** Used for the main chat service (sending/receiving public and private messages), ensuring reliable data delivery.
      * **UDP:** Used by a separate client to query and retrieve the list of currently connected users from the server.
  * **Multi-Client Handling:** The server uses `threading` and the `select` module to efficiently manage multiple concurrent TCP client connections.
  * **Public and Private Messaging:**
      * **Public Chat:** Clients can send messages to all other connected users.
      * **Private Chat:** Clients can target specific users for direct, private conversations.
  * **Real-time User Listing (UDP Query):** A dedicated UDP client can be used at any time to get an up-to-date list of all active TCP users.

## ⚙️ Technologies Used

| Category | Technology/Library | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core implementation of server and clients. |
| **Networking** | `socket` | Used for all TCP/UDP communication. |
| **Concurrency** | `threading` | Used on the server to handle multiple client connections simultaneously. |
| **I/O Multiplexing**| `select` | Used on the server to monitor multiple sockets (TCP listener and UDP socket) for incoming data. |

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.x installed on your machine.

### How to Run

1.  **Start the Server:**
    Open a terminal and run the main server script.

    ```bash
    python server.py
    ```

    *(The server will start listening on port 12000 for both TCP and UDP.)*

2.  **Start TCP Clients (Chat Users):**
    Open multiple separate terminals to simulate different users.

    ```bash
    python TCPclient.py
    ```

      * Upon starting, clients must send their first message in the format `username/msg_type/content` to register with the server (e.g., `Ali/public/Hello everyone!`).

3.  **Query the User List (UDP Client):**
    Open a separate terminal to check the active users.

    ```bash
    python UDPclient.py
    ```

    *(This client sends a UDP request and immediately prints the list of registered users received from the server.)*

### Messaging Format

  * **Public Message:** `[Your_Username]/public/[Your_Message]`
  * **Private Message:** `[Your_Username]/private/[Receiver_Username]:[Private_Message]`

## 🧑‍💻 Code Highlights

The use of the `select` module in `server.py` allows the application to monitor the listening TCP socket and the UDP socket simultaneously in a non-blocking manner, which is a hallmark of efficient network server design.
