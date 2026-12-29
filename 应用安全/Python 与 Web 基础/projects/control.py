services = {"ssh":22,"dns":53,"http":80,"https":443}
ports=[22,53,80,443]

for port in ports:
    if port == 22:
        print(port,"shi SSH")
    elif port == 443:
        print(port,"shi HTTPS")
    else:
        print(port,"shi others")

service = input("please input nick of service:")
if service in services:
    print(service,"`s port is",services[service])
else:
    print("no this service")
