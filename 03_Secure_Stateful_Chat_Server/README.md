# Advanced Network Chat Server with Security & State Management

## 🌟 Project Overview

This is an advanced multi-client chat application featuring user authentication, session management, message history, and user state control (available/busy). The server utilizes a hybrid TCP/UDP approach for communication and employs the **Fernet symmetric encryption** method from the `cryptography` library to securely store user passwords.

The project demonstrates robust server design, client-side concurrency, and essential security practices in network programming.

## ✨ Key Features & Functionality

### 1\. Secure User Authentication (TCP)

  * **Sign Up:** Users can create an account. Passwords are immediately **encrypted** using Fernet before being stored in the server's user list (`allClients`).
  * **Login:** Users authenticate using their username and password. The server decrypts the stored password for verification. Upon successful login, the client receives their **message history**.
  * **User Object (OOP):** The server utilizes a dedicated `User` class (in `user.py`) to manage user data, including username, encrypted password, message history, and status (`state`).

### 2\. Message Handling (TCP)

  * **Message Types:** Supports **Public**, **Private (P2P)**, and **Group** messaging.
  * **State-Aware Delivery:** Messages are **only delivered** to users who are currently *online* and marked as **"Available"** (`state=1`). If the receiver is *Busy*, the sender is notified.
  * **History Logging:** All received public, private, and group messages are logged into the receiver's `history` upon successful delivery.
  * **Current Time Stamping:** Messages are timestamped on the client-side before sending.

### 3\. User Status and Availability (State Management)

  * Clients can set their initial **availability state** (1: Available, 0: Busy) upon login/signup.
  * Users marked as **"Busy"** (`state=0`) cannot receive messages until they change their state (though the current client implementation hard-blocks the busy client from sending messages).

### 4\. Hybrid Networking (TCP/UDP)

  * **TCP:** Used for all core services: Sign Up, Login, and message transmission (reliable, connection-oriented).
  * **UDP:** Used for connectionless queries to retrieve the **list of currently online and active usernames**.

## ⚙️ Technologies Used

| Category | Technology/Library | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core implementation. |
| **Networking** | `socket`, `select` | Socket programming for communication and I/O multiplexing. |
| **Security** | `cryptography.fernet` | Symmetric encryption for secure password storage. |
| **Concurrency** | `threading` | Used on the server to handle multiple client connections concurrently. |
| **OOP** | `user.py` | Defines the `User` class for structured data management. |

## 🚀 Getting Started

### Prerequisites

You need to install the required cryptographic library:

```bash
pip install cryptography
```

### How to Run

1.  **Start the Server:**
    Open a terminal and run the main server script.

    ```bash
    python server.py
    ```

2.  **Start TCP Client(s):**
    Open one or more separate terminals for chat users.

    ```bash
    python TCPclient.py
    ```

      * **Usage:** Follow the on-screen prompts for Sign Up or Login.
      * **Message Format (after successful login):**
          * **Public:** `public/This is a public message.`
          * **Private:** `private/ReceiverUsername:Hello privately.`
          * **Group:** `group/User1,User2,User3:Team chat message.`

3.  **Query the User List (UDP Client):**
    Open a separate terminal to check the active users.

    ```bash
    python UDPclient.py
    ```

## 🧠 Code Highlights

The project showcases several critical engineering skills:

  * **Security Implementation:** The use of **Fernet Encryption** (`key = Fernet.generate_key()`) for passwords is a key highlight, demonstrating awareness of basic data security.
  * **State and Logic Management:** Functions like `signUp_handler`, `login_handler`, and the `isBusy` check show complex server-side logic for managing user sessions and permissions.
  * **Decoupled Architecture:** Separating the user data structure into the `user.py` module improves code organization and maintainability.
