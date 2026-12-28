import requests


def get_api_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url, timeout=10)

        print("Status Code", response.status_code)
        data = response.json()

        return data

    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Network/connection error.")
    except requests.exceptions.HTTPError as exc:
        print(f"HTTP error: {exc}")
    except ValueError:
        print("Response was not valid JSON.")
    except requests.exceptions.RequestException as exc:
        print(f"Request failed: {exc}")

    return None


def create_support_ticket(ticket):

    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "title": "Customer Support Ticket",
        "body": ticket,
        "userId": 1
    }

    # Send POST request here
    try:

        response = requests.post(url, payload, timeout=10)

        print("Status Code", response.status_code)

        data = response.json()
        return data

    # Return JSON response

    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Network/connection error.")
    except requests.exceptions.HTTPError as exc:
        print(f"HTTP error: {exc}")
    except ValueError:
        print("Response was not valid JSON.")
    except requests.exceptions.RequestException as exc:
        print(f"Request failed: {exc}")

    return None


if __name__ == "__main__":

    # result = get_api_data()
    # print(result)

   
    result = create_support_ticket("My order has not been delivered even after 7 days. Please help me.")
    print(result) 
