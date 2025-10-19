# OPNsense Transmission Proxy

This project is a Node.js/TypeScript backend proxy for managing OPNsense and Transmission. It provides a REST API for a frontend dashboard to interact with these services securely.

## Features

-   **OPNsense API Client:** Manage firewall aliases, and monitor WireGuard and interface status.
-   **Transmission RPC Client:** Add, start, stop, and remove torrents.
-   **Torrent Search:** Search for torrents using the Tortuga library.
-   **Docker Support:** The application is fully containerized for easy deployment.

## Prerequisites

-   Docker
-   Docker Compose

## Getting Started

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd opnsense-transmission-proxy
    ```

2.  **Configure the application:**

    Copy the example configuration file `config.example.json` to `config.json` and update it with your credentials.

    ```bash
    cp config.example.json config.json
    ```

    Now, edit `config.json` to replace the placeholder values with your actual credentials.

3.  **Build and run with Docker Compose:**

    ```bash
    docker-compose up --build
    ```

    The application will be available at `http://localhost:3000`.

## API Endpoints

-   `GET /api/health`: Health check.
-   `GET /api/opnsense/interfaces`: Get OPNsense interface statistics.
-   `GET /api/opnsense/wireguard`: Get OPNsense WireGuard status.
-   `POST /api/opnsense/aliases/:aliasName/update`: Update an OPNsense firewall alias.
-   `GET /api/torrents`: Get a list of torrents from Transmission.
-   `POST /api/torrents/add`: Add a new torrent to Transmission.
-   `GET /api/torrent/search`: Search for torrents.
