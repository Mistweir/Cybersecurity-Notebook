def check_port(port):
    if port == 22:
        return "SSH"
    elif port == 443:
        return "HTTPS"
    else:
        return "others"

for port in [22,53,80,443]:
    result = check_port(port)
    print(port,result)
