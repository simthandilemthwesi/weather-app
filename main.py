import flet as ft
import requests

# A handy dictionary to map our SA cities
SA_CITIES = {
    "Johannesburg": {"lat": -26.2041, "lon": 28.0473},
    "Pretoria": {"lat": -25.7479, "lon": 28.2293},
    "Cape Town": {"lat": -33.9249, "lon": 18.4241},
    "Durban": {"lat": -29.8587, "lon": 31.0218},
    "Bloemfontein": {"lat": -29.0852, "lon": 26.1596},
    "Port Elizabeth / Gqeberha": {"lat": -33.9608, "lon": 25.6022},
    "East London / KuGompo City": {"lat": -33.0153, "lon": 27.9116},
    "Kimberley": {"lat": -28.7282, "lon": 24.7499},
    "Polokwane": {"lat": -23.9045, "lon": 29.4689},
    "Nelspruit / Mbombela": {"lat": -25.4753, "lon": 30.9694},
    "George": {"lat": -33.9883, "lon": 22.4594}
}

# Custom Color Palette
NAVY_BLUE = "#1A2F4C"   
SKY_BLUE = "#3498DB"     
SOFT_BLUE = "#EBF5FB"     
SUN_YELLOW = "#F1C40F"    
ERROR_RED = "#E74C3C"    

def main(page: ft.Page):
    page.title = "ZA LIVE Weather Dashboard"
    
    page.bgcolor = ft.Colors.WHITE
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 30

    # Logo
    app_logo = ft.Image(
        src="logo.png",
        width=110,
        height=110,
    )

    # Header Title
    header_title = ft.Text(
        "ZA Live Weather Dashboard", 
        size=28, 
        weight=ft.FontWeight.W_800, 
        color=NAVY_BLUE, 
        text_align=ft.TextAlign.CENTER
    )
    
    # City selector
    city_selector = ft.Dropdown(
        options=[ft.dropdown.Option(city, style=ft.TextStyle(color=NAVY_BLUE)) for city in SA_CITIES.keys()],
        value="Johannesburg",
        width=280,
        color=NAVY_BLUE,
        bgcolor=ft.Colors.WHITE,
        menu_style=ft.MenuStyle(bgcolor=ft.Colors.WHITE),
    )
    
    status_label = ft.Text("Select a city and hit refresh.", size=14, color="#7F8C8D", italic=True)
    temp_display = ft.Text("-- °C", size=65, weight=ft.FontWeight.BOLD, color=NAVY_BLUE)
    wind_display = ft.Text("Wind: -- km/h", size=18, weight=ft.FontWeight.W_500, color=SUN_YELLOW)

    def get_weather(e):
        selected_city = city_selector.value
        lat = SA_CITIES[selected_city]["lat"]
        lon = SA_CITIES[selected_city]["lon"]
        
        api_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

        # Loading State
        status_label.value = f"Fetching data for {selected_city}..."
        status_label.color = SKY_BLUE
        temp_display.value = "-- °C"
        wind_display.value = "Wind: -- km/h"
        page.update()

        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            
            weather_data = response.json()
            current = weather_data["current_weather"]
            
            # Success State
            temp_display.value = f"{current['temperature']} °C"
            wind_display.value = f"Wind: {current['windspeed']} km/h"
            
            status_label.value = "Successfully Updated"
            status_label.color = "#27AE60"
            
        except requests.exceptions.RequestException as err:
            # Error State
            status_label.value = "Connection Error. Please check your internet."
            status_label.color = ERROR_RED
            print(f"Debug Log: {err}")
            
        page.update()

    # Refresh Button
    refresh_btn = ft.Button(
        "Refresh Weather", 
        icon=ft.Icons.REFRESH_ROUNDED, 
        on_click=get_weather,
        bgcolor=SKY_BLUE,
        color=ft.Colors.WHITE,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10),
            padding=ft.Padding.symmetric(horizontal=25, vertical=15), 
            elevation=4,
        )
    )

    # Layout of the app
    page.add(
        ft.Container(
            content=ft.Column(
                controls=[
                    app_logo,
                    header_title,
                    ft.Text("Location", size=13, color="#7F8C8D", weight=ft.FontWeight.W_600),
                    city_selector,
                    ft.Divider(color="#D5D8DC", height=30),
                    temp_display,
                    wind_display,
                    ft.Divider(color="#D5D8DC", height=30),
                    status_label,
                    refresh_btn
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
            ),
            padding=ft.Padding.all(35),
            border_radius=20,
            bgcolor=SOFT_BLUE, 
            width=380,
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=20,
                color="#1A2F4C20",
                offset=ft.Offset(0, 10)
            )
        )
    )

if __name__ == "__main__":
    ft.run(main)