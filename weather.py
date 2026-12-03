
import requests

API_KEY = "3231095df4c52c12ac064858f48f1ff4"

def get_weather():
    print("\n===== WEATHER APP =====")

    city = input("Enter city name: ")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if response.status_code == 200:
            print("\n----- WEATHER DETAILS -----")
            print("City:", data["name"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Weather:", data["weather"][0]["description"])
            print("Humidity:", data["main"]["humidity"], "%")
            print("Wind Speed:", data["wind"]["speed"], "m/s")
            print("---------------------------")

        elif response.status_code == 404:
            print("Error: City not found!")

        elif response.status_code == 401:
            print("Error: Invalid API key!")

        else:
            print("Error:", data.get("message", "Unable to get weather"))

    except requests.exceptions.ConnectionError:
        print("Error: Please check your internet connection.")

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Try again.")

    except requests.exceptions.RequestException:
        print("Error: Something went wrong.")


if __name__ == "__main__":
    get_weather()
