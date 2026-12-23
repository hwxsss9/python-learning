log_table = [
    "192.168.1.1 login failed",
    "192.168.10.5 login success",
    "192.168.1.1 login failed",
    "192.168.2.1 login success",
    "192.168.5.1 login failed",
    "192.168.1.1 login failed",
    "192.168.2.1 login failed",
    "192.168.19.15 login success"
]

count = {}
for line in log_table:
    if "failed" in line:
        ip = line.split()[0]
        count[ip] = count.get(ip,0) + 1

for ip in count:
    print(ip, count[ip])
    if count[ip] >= 3:
        print("警告", ip, "疑似暴力破解")