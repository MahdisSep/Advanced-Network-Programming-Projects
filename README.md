# 🌐 Advanced Network Programming Projects (TCP/UDP, Security & Concurrency)

This repository contains a collection of challenging projects and exercises implemented during the **Computer Networks** course. These implementations showcase proficiency in core network programming concepts, concurrent server design, multi-protocol communication, and basic application security.

## 🚀 Skills Demonstrated

* **Network Protocols:** Mastery of both connection-oriented (TCP) and connectionless (UDP) socket programming.
* **Concurrency & Performance:** Use of `threading` and the `select` module for efficient, non-blocking multi-client server handling.
* **Security:** Implementation of symmetric encryption (Fernet) for secure storage of sensitive data (passwords).
* **System Design:** Designing stateful servers with features like user authentication, session management, and message logging.
* **Hybrid Servers:** Developing servers that simultaneously manage different services over a single port using diverse protocols.

## 📂 Project Structure

| Folder | Title | Key Features |
| :--- | :--- | :--- |
| **01_Basic_Hybrid_Chatbot_ClientList_Query** | Multi-Client Chat System | TCP for reliable chat, UDP for querying active user list. Multi-client handling via threading. |
| **02_Hybrid_Data_Processing_Server** | Protocol-Specific Data Services | Single server offering distinct string analysis services based on incoming protocol (complex data encoding on TCP, reversal on UDP). |
| **03_Secure_Stateful_Chat_Server** | Advanced Chat with Authentication | **Fernet Encryption** for passwords, Sign Up/Login, state-aware message delivery, message history, and user state management (Available/Busy). |

---

## 🛠 Technology Stack

* **Language:** Python 3.x
* **Libraries:** `socket`, `threading`, `select`, `cryptography`

---

*Refer to the individual `README.md` files within each sub-folder for detailed running instructions and specific features of each project.*