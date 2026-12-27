# Server information
server_id = "EC2-1001"
region = "us-east-1"
total_servers = 10
hourly_cost = 0.25
is_running = True
maintenance_data = None

# infrastructure report
print("\n===== SERVER INFORMATION =====\n")

print(f"Server ID: {server_id}")
print(f"Region: {region}")
print(f"Total Servers: {total_servers}")
print(f"Hourly cost: ${hourly_cost:.2f}")
print(f"Running: {is_running}")
print(f"maintenance Data: {maintenance_data}")