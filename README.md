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


## **FOLLOW UP QUESTIONS**
These questions come directly from the notion page and my answers follow each question.
1. How would you ensure that any AI-generated suggestions are appropriate?
    Prompt engineering: Tell the model to not generate any nsfw/adult content.
    Model Selection: Leverage popular AI providers that can provide content filtering options on their platform when configuring access/endpoint.
    Post Processing: Could have a defined blacklist of naughty words to check model responses against.
2. How would you protect this service from attempts to leak AI internals, such as system prompts?
    Input sanitization: All user input strictly validated and sanitized.
    Minimalist responses: configuring the output schema to only return set fields.
3. How would you keep costs low for this service? If using a third party for an AI model, how would you avoid bad actors causing high usage/costs?
    AI model selection: use a cost-effective and smaller model like Gemini 1.5 Flash, GPT-4o or small local model like TinyLlama
    Rate Limiting: Don't allow users to spam the service from a specific IP address.
    Budget Alerts: Configure cost monitoring on the service endpoint.
4. What would you change about running your service in a high-traffic production environment? What supporting services would be useful?
    CI/CD: Automated testing and deploying enableing faster deployment of service
    Load Balancing: Place a load balancer in front of the service to distribute incoming requests evenly across containers running the service.
5. What’s something you would add to or change about your solution if you had a week to work on it?
    Local TinyLlama working: I'd get a local model running. I'd connect it to the front end like mentioned in the notion.