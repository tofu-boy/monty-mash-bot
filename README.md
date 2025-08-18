# monty-mash-bot
This is a repo for a coding challenge in which I am to create a http endpoint to get an AI to generate MASH categories and summise completed MASH games.
[How to play mash.](https://lifehacker.com/how-to-play-mash-1809951633)
## Getting Started

### Prerequisites

- Python 3.12+
- `pipenv`

### Installation & Setup

1.  **Install dependencies:**
    ```bash
    pipenv install
    ```

2.  **Set up environment variables:**
    Copy the example environment file, then add your API key to the new `.env` file.
    ```bash
    cp .env.example .env
    ```

3.  **Run the application:**
    ```bash
    pipenv run python3 main.py
    ```

4. **View the docs:**
    Once the app is running navigate to localhost:8000/docs and see the swagger documentation



## Observability

To ensure the service is reliable and easy to monitor, several observability features have been included.

### Structured Logging
The application uses Python's built-in `logging` module to output structured logs to standard output. In a production environment, you would typically configure a log collector to ship these logs to a centralized logging platform (e.g., ELK Stack, Datadog, Splunk).

### Health Check
A health check endpoint is available to verify that the service is running and responsive.

*   **Endpoint:** `GET /health`
*   **Success Response:** `{"status": "ok"}`

### Metrics
The service exposes a `/metrics` endpoint in Prometheus format, providing key application metrics like request latency, counts, and error rates. This endpoint can be scraped by a Prometheus server for monitoring and alerting.

*   **Endpoint:** `GET /metrics`

## Running in Production (Low-Traffic)

While `uvicorn` is excellent for development, for a production environment, it's recommended to use a process manager like Gunicorn to handle the Uvicorn workers. This provides more robustness and better performance.

1.  **Install Gunicorn:**
    Gunicorn has been added as a project dependency. Ensure it's installed by running:
    ```bash
    pipenv install
    ```

2.  **Run with Gunicorn:**
    Use the following command to start the application with 4 worker processes. `pipenv run` will automatically load the variables from your `.env` file.
    ```bash
    pipenv run gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
    ```
    

### Testing

1. **Install dev dependencies**
    ```bash
    pipenv install --dev
    ```

2. **run unit tests**
    ```bash
    pipenv run pytest
    ```
