import socket
duankoubiao = [22, 80, 443 , 3389, 135 , 9999]
zidian = {
    22: "SSH，远程登录",
    80: "HTTP，网页",
    443: "HTTPS，加密网页",
    53: "DNS，域名解析",
    3389: "RDP，远程桌面",
    135: "RPC，系统服务",
    9999: "其他端口"
}
def get_zidian(port):
    return zidian.get(port, "其他端口")
def check_port(port):
    s = socket.socket()          # 造插座：工具箱.工具()
    s.settimeout(1)               # 设超时
    result = s.connect_ex(("127.0.0.1", port))   # 试连接
    s.close()                 # 关插座
    return result == 0        # 判断是不是0
count = 0
with open("report.txt", "w") as f:
    for port in duankoubiao:
        if check_port(port):
            status = "开着"
            count = count + 1
            f.write(str(port) + " " + get_zidian(port) + " " + status + "\n")
        else:
            status = "没开"
        print(port, get_zidian(port), status)
print("共检查", len(duankoubiao), "个端口，开着", count, "个")