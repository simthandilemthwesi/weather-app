# ZA LIVE Weather Dashboard

A simple weather dashboard built with Python and Flet that lets you check live weather conditions for major cities across South Africa. The app pulls real-time data from the Open-Meteo API and displays the current temperature and wind speed in an easy-to-use interface.

## Features

- Fetches live weather data using the Open-Meteo API (no API key required).
- Supports 11 major South African cities, including Johannesburg, Cape Town, Durban, Pretoria, and more.
- Clean and straightforward user interface built with Flet, Features a consistent blue color theme, custom logo, and loading states.
- Loading indicator while weather data is being retrieved.
- Handles connection issues gracefully and displays helpful error messages if data cannot be fetched.

## Requirements

Before running the application, make sure you have Python installed on your system.

You'll also need the following Python packages:

- `flet`
- `requests`

## Getting Started

### 1. Open a terminal

Navigate to the project directory:

```bash
cd path/to/project
```

### 2. Create a virtual environment (recommended)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install flet requests
```

### 4. Run the application

```bash
flet run main.py
```

To launch the app in your web browser instead, run:

```bash
flet run main.py --web
```

## How to Use

1. Select a city from the dropdown menu.
2. Click the **Refresh Data** button.
3. Wait a moment while the latest weather information is retrieved.
4. View the current temperature and wind speed for the selected location.

## Data Source

Weather information is provided by the [Open-Meteo](https://open-meteo.com/) API, a free weather service that does not require an API key.

## License

This project is provided for educational and learning purposes. Feel free to modify and expand it to suit your needs.