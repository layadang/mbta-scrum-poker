# MBTA Scrum Poker

Scrum-planning app that is also (green line) MBTA themed! Built for real-time sync for a fun collaborative session.

## Installation

This project uses package manager [`uv`](https://docs.astral.sh/uv/getting-started/installation/). To get started:

```bash
uv venv
uv sync
```

> This Django project uses PostgresSQL as a database and Redis as a message broker. The server is ran as an ASGI application using [`daphne`](https://github.com/django/daphne/). Finally, it is deployed using [Render](https://render.com/).

Make sure PostgreSQL and Redis are running locally and environment variables ([`example.env`](/example.env)) is configured before starting the server:

```bash
chmod +x run-local
./run-local
```

## Contributing

This is a simple app I made as a beginner to Django, WebSockets, and asynchronous messaging. Therefore, there are plenty of areas I know could be better. This project (most likely) will not be maintained, but any contributions or suggestions in the mean time is welcome.

Feel free to reach out by email at [layadang03@gmail.com](mailto:layadang03@gmail.com).
