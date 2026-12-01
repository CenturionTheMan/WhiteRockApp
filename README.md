# Introduction

<img width="1477" height="723" alt="image" src="https://github.com/user-attachments/assets/3c0be094-0a04-45e0-ad4a-52a42a56c1f1" />

The WhiteRockApp project (Stone WhiteRock) is a web application designed to collect market data
and display trading signals for a selected set of financial instruments.
For each instrument, the application presents a daily signal - **BUY**, **SELL** or **HOLD** -
together with a confidence level and a price chart.

The project was created as part of a university project exploring data analysis,
signal processing and system design in financial contexts.
It is intended strictly for educational and research purposes
and **does not constitute financial advice** of any kind.

The application tracks 29 instruments, grouped into:

- commodities (e.g. gold, silver, crude oil, natural gas, wheat)
- currency pairs (e.g. EUR/USD, GBP/JPY, USD/CAD)
- Polish stocks from the Warsaw Stock Exchange (e.g. CD Projekt, ORLEN, PKO BP)
- US stocks (e.g. Apple, Microsoft, NVIDIA)
- the S&P 500 ETF (SPY)

Market data is downloaded from Yahoo Finance using the [yfinance](https://github.com/ranaroussi/yfinance) library.

> **Note:** the signal generation model is not implemented yet.
> At the moment, signals are generated randomly as a placeholder,
> so that the whole data flow and the user interface can be developed and tested.

# Project structure

```
WhiteRockApp/
├── Backend/                    # REST API (FastAPI)
│   ├── main.py
│   └── routers/                # Endpoints: stocks, candles, prices, signals
├── Scheduler/                  # Background jobs (APScheduler)
│   ├── scheduler.py
│   └── jobs/
│       ├── init_stocks.py      # Adds the tracked instruments to the database
│       ├── fetch_market_data.py# Downloads daily price candles from Yahoo Finance
│       └── predict_signals.py  # Generates BUY / SELL / HOLD signals
├── Frontend/                   # Web interface (React + TypeScript + Vite)
│   └── src/
│       ├── components/         # Dashboard, signals list, stock details, help page
│       ├── api/                # Communication with the backend
│       └── hooks/
├── shared/                     # Database connection and table definitions (SQLAlchemy)
├── docker-compose.yaml         # Base configuration of all services
├── docker-compose.dev.yaml     # Development overrides
├── docker-compose.prod.yaml    # Production overrides
├── Makefile                    # Shortcuts for running the application
└── .env.example                # Template of environment variables
```

The application consists of four services running in Docker containers:

- **db** - PostgreSQL database storing instruments, price candles and signals
- **scheduler** - downloads new market data every day at 01:30 UTC and generates signals at 02:00 UTC
- **backend** - REST API providing the data to the frontend
- **frontend** - web interface, served by Vite in development and by nginx in production

# User guide

### Requirements

To run the application, the user needs:

- [Docker](https://www.docker.com/) with Docker Compose
- `make` (optional, the commands can also be run directly)

### Configuration

The application reads its settings from environment files.
To create them, the user copies the template:

```bash
git clone https://github.com/CenturionTheMan/WhiteRockApp.git
cd WhiteRockApp
cp .env.example .env.dev
```

and fills in the values, for example:

```
POSTGRES_USER=whiterock
POSTGRES_PASSWORD=password
POSTGRES_DB=whi

DATABASE_URL=postgresql://whiterock:password@db:5432/whi

VITE_API_URL=http://localhost:8000
```

For production, the same is done with a `.env.prod` file.

### Running the application

The development version can be launched with:

```bash
make dev
```

After startup, the following addresses are available:

- `http://localhost:5713` - web interface
- `http://localhost:8000/docs` - interactive API documentation
- `localhost:5433` - PostgreSQL database (e.g. for DBeaver)

In development mode, changes in the code are reloaded automatically.
On the first start, the scheduler immediately adds the instruments,
downloads the last 90 days of prices and generates signals for the past week.

The production version can be built and launched with:

```bash
make prod-build
make prod
```

Other useful commands:

- `make dev-d` - run the development version in the background
- `make logs` - show logs of all services
- `make ps` - show running services
- `make down` - stop the application

### Using the application

The web interface consists of three pages:

- **Dashboard** - an overview of the global market sentiment and a preview of selected instruments
- **Details** - a table of the latest signals for all instruments, with search, filtering and sorting,
  and a price chart with signal details for the selected instrument
- **Help** - answers to frequently asked questions about the project

# License

The project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
