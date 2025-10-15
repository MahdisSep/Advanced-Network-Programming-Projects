# Hybrid Network Data Processor (TCP/UDP)

## 🌟 Project Overview

This project implements a concurrent network server that provides two distinct string processing services based on the communication protocol used: **TCP** for specialized character analysis and numeric encoding, and **UDP** for simple string reversal and frequency analysis. This setup effectively demonstrates the simultaneous handling of different network services through a single server using I/O multiplexing (`select`).

## ✨ Key Features & Functionality

The server differentiates its logic based on the incoming connection type:

### 1\. TCP Service (Specialized String Analysis)

  * **Custom Numeric Encoding:** Converts an input string to a sequence of numbers based on a custom encoding scheme.
      * `a` and `b` map to `0`.
      * `c` and `d` map to `1`.
      * ... up to `y` and `z` mapping to `12`.
  * **Minimum Repetition Character Value:** Identifies the character(s) that appear the *minimum* number of times in the input string.
  * **Maximum ASCII Value Selection:** From the characters with the minimum repetition, the one with the highest ASCII value is selected, and its corresponding **custom numeric encoding value** (0-12) is returned.
  * **Response Format:** The server returns a string containing the numeric-encoded string, followed by a comma, and the selected minimum repetition character's encoding value (e.g., `"01201,3"`).

### 2\. UDP Service (String Reversal and Frequency)

  * **String Reversal:** The input message is immediately reversed.
  * **Most Frequent Character:** The single most frequently repeated character in the *reversed* string is identified.
  * **Response Format:** The server returns the reversed string in **uppercase**, appended with a comma and the most frequent character (e.g., if input is "test", reversed is "tset". If 't' is most frequent, output is `"TSET,T"`).

## ⚙️ Technologies Used

| Category | Technology/Library | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core implementation of server and clients. |
| **Networking** | `socket` | Used for all TCP/UDP communication. |
| **Concurrency** | `threading` | Used on the server to handle concurrent TCP connections and separate UDP processing. |
| **I/O Multiplexing**| `select` | Used on the server to monitor both the TCP listening socket and the UDP socket simultaneously. |
| **Data Analysis** | `collections.Counter` | Efficiently counting character frequencies. |

## 🚀 Getting Started

### Prerequisites

Ensure Python 3.x is installed.

### How to Run

1.  **Start the Server:**
    Open a terminal and run the main server script.

    ```bash
    python Server.py
    ```

    *(The server will start listening on port 12000 for both TCP and UDP.)*

2.  **Run TCP Client:**
    Open a separate terminal to interact with the TCP data processing service.

    ```bash
    python TCPClient.py
    ```

3.  **Run UDP Client:**
    Open another terminal to test the UDP reversal service.

    ```bash
    python UDPClient.py
    ```

## 🧠 Code Highlights

The **`Server.py`** demonstrates advanced Python string manipulation and server design principles:

  * The implementation of `select.select()` ensures the server can efficiently manage two different types of network traffic (TCP streams and UDP datagrams) without blocking.
  * The use of `threading` allows the server to handle continuous TCP connections while remaining responsive to incoming UDP requests.
  * The functions `make_alphabet_dictionary`, `convert_string_to_number`, and `find_letters_with_minimum_repetition` showcase complex, custom data processing logic.

