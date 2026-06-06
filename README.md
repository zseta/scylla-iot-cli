# scylla-iot-cli

A minimalistic IoT temperature CLI app that demonstrates the fundamentals of ScyllaDB. It models time-series sensor data with a single table and two queries: writing temperature readings and reading recent history per device.

## Prerequisites

- **Python 3.11+** managed via [uv](https://docs.astral.sh/uv/)
- **ScyllaDB** — a running instance (local, Docker, or [ScyllaDB Cloud](https://cloud.scylladb.com/) cluster)

## Running Locally

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd scylla-iot-cli
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Configure the connection**

   ```bash
   cp example.env .env
   # Edit .env and set SCYLLA_CONTACT_POINTS to your ScyllaDB node IP(s)
   # e.g. SCYLLA_CONTACT_POINTS=127.0.0.1
   # For ScyllaDB Cloud, use the contact point from your cluster's connection info
   ```

4. **Initialize the schema**

   ```bash
   uv run main.py init
   ```

5. **Record a temperature reading**

   ```bash
   uv run main.py record "sensor-A" 22.5
   ```

6. **Read recent history**

   ```bash
   uv run main.py read "sensor-A" --limit 5
   ```
