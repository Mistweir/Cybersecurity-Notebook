ports = [22,53,80,443]
services = {"ssh":22,"dns":53,"http":80,"https":443}

print(ports[0])
print(ports[-1])
print(len(ports))
print(services["https"])

ports.append(8080)
services["redis"] = 6379
print(ports)
print(services)
