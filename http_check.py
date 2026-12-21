import requests
import time
from datetime import datetime

#services to monitor
services = {
    "Google": "https://www.google.com",
    "GitHub": "https://github.com",
    "Music API": "http://127.0.0.1:8000/health",
    "Invalid API": "http://127.0.0.1:8000/invalid"
}

monitoring_history = []

def check_api(url):
    status_code = None
    response_time = None

    start_time = time.perf_counter()
    try:
        response = requests.get(url, timeout=5)
        status_code = response.status_code

    except requests.exceptions.Timeout:
        status_code = "Timeout"
    except requests.exceptions.ConnectionError:
        status_code = "Connection Error"
    except requests.exceptions.RequestException:
        status_code = "Request Error"
    
    end_time = time.perf_counter()
    response_time = (end_time - start_time) * 1000  # Convert to milliseconds

    return {
        "status_code": status_code, 
        "response_time": round(response_time, 2),
        "url": url
        }

def classify_status(status) -> str:
    if status == 200:
        return "Healthy"  
    elif status in [500, 503]:
        return "Critical"
    elif status == 404:
        return "Unhealthy"
    elif status == "Timeout":
        return "Unhealthy"
    elif status == "Connection Error":
        return "Unreachable"
    elif status == "Request Error":
        return "Error"
    else:
        return "Unhealthy"

def classify_performance(response_time) -> str:
    if response_time < 200:
        return "Fast"
    elif response_time < 500:
        return "Normal"
    elif response_time < 1000:
        return "Slow"
    else:
        return "Critical"


def calculate_uptime(total_checks, healthy_checks) ->float:
    if total_checks == 0:
        return 0.00
    return round((healthy_checks / total_checks) * 100, 2)


while True:
    check_endpoints = input("Do you want to check the API endpoints? (yes/no): ").strip().lower()
    if check_endpoints == "no":
        print("Exiting the API health check.")
        break
    print("\nAPI Health Check Results:")
    print("-" * 80)
 
    record = {}

    healthy = 0
    unhealthy = 0
    unreachable = 0
    critical = 0
    error = 0

    for service, url in services.items():
        result = check_api(url)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if isinstance(result['status_code'], int):
            performance_status = classify_performance(result['response_time'])
        else:
            performance_status = "N/A"

        health_status = classify_status(result['status_code'])

        if health_status == "Healthy":
            healthy += 1
        elif health_status == "Unhealthy":
            unhealthy += 1
        elif health_status == "Unreachable":
            unreachable += 1
        elif health_status == "Critical":
            critical += 1
        elif health_status == "Error":
            error += 1      

        record = {"service": service,
                      "url": result['url'], 
                       "status_code": result['status_code'],
                       "Health Status": health_status,
                       "response_time": result['response_time'],
                       "Performance Status": performance_status,
                       "timestamp": timestamp}
        monitoring_history.append(record)
    
    for record in monitoring_history:
            print(f"{record['timestamp']} - {record['service']} ({record['url']}): Status Code: {record['status_code']}, Response Time: {record['response_time']} ms, Health Status: {record['Health Status']}, Performance Status: {record['Performance Status']}")
    print("-" * 80)
    print(f"Healthy: {healthy}")
    print(f"Unhealthy: {unhealthy}")
    print(f"Unreachable: {unreachable}")
    print(f"Critical: {critical}")
    print(f"Error: {error}")
    print("-" * 80)
    time.sleep(10)  # Wait for 10 seconds before the next check

