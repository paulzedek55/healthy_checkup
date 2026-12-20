services = {
    "Google": 200,
    "GitHub": 200,
    "Payment API": 503,
    "Music API": 404,
    "Weather API": 200
}

healthy_count = 0

def check_status(status):
    if status == 200:
        return "Healthy"
    elif status == 500 or status == 503:
        return "Critical"

    return "Unhealthy"

for api, status in services.items():
    health_status = check_status(status)
    print(f"{api}: {health_status}")
    if health_status == "Healthy":
        healthy_count += 1


print(f"\nSummary:")
print(f"Healthy APIs: {healthy_count}")
print(f"Unhealthy APIs: {len(services) - healthy_count}")

if services:
    availablity_percentage = (healthy_count / len(services)) * 100
else:
    availablity_percentage = 0.0
print(f"Availability Percentage: {availablity_percentage:.2f}%")