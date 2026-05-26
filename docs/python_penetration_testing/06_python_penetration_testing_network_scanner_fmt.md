# Python 网络扫描器

端口扫描可以定义为一种监视技术，用于定位特定主机上可用的开放端口。网络管理员、渗透测试人员或黑客都可以使用此技术。我们可以根据需要配置端口扫描器，以从目标系统获取最多的信息。

现在，考虑运行端口扫描后我们可以获得的信息 -
*   有关开放端口的信息。
*   有关每个端口上运行的服务的信息。
*   目标主机的操作系统和MAC地址信息。

端口扫描就像一个小偷想要进入一个房子，通过检查每扇门窗来看看哪些是开着的。如前所述，用于通过互联网进行通信的 TCP/IP 协议簇由 TCP 和 UDP 两个协议组成。这两种协议都有 0 到 65535 端口。由于始终建议关闭我们系统中不必要的端口，因此本质上有超过 65000 个门（端口）需要锁定。这些 65535 端口可以分为以下三个范围 -
*   系统或众所周知的端口：从0到1023
*   用户或注册端口：从 1024 到 49151
*   动态或私有端口：全部 > 49151

## 使用 Socket 的端口扫描器

在上一章中，我们讨论了套接字是什么。现在，我们将使用套接字构建一个简单的端口扫描器。以下是使用套接字进行端口扫描的 Python 脚本 -
```python
from socket import *
import time
startTime = time.time()

if __name__ == '__main__':
   target = input('Enter the host to be scanned: ')
   t_IP = gethostbyname(target)
   print ('Starting scan on host: ', t_IP)

   for i in range(50, 500):
      s = socket(AF_INET, SOCK_STREAM)

      conn = s.connect_ex((t_IP, i))
      if(conn == 0) :
         print ('Port %d: OPEN' % (i,))
      s.close()
print('Time taken:', time.time() - startTime)
```

当我们运行上面的脚本时，它会提示输入主机名，您可以提供任何主机名，例如任何网站的名称，但要小心，因为端口扫描可能被视为或解释为犯罪。未经您所针对的服务器或计算机所有者的明确书面许可，我们绝不应对任何网站或 IP 地址执行端口扫描程序。端口扫描类似于去某人的房子检查他们的门窗。这就是为什么建议在本地主机或您自己的网站（如果有）上使用端口扫描器。

### 输出

上面的脚本生成以下输出 -
```
Enter the host to be scanned: localhost
Starting scan on host: 127.0.0.1
Port 135: OPEN
Port 445: OPEN
Time taken: 452.3990001678467
```

输出显示，在 50 到 500 的范围内（如脚本中提供的），此端口扫描器发现两个端口 - 端口 135 和 445，处于打开状态。我们可以更改此范围并检查其他端口。

## 使用 ICMP 的端口扫描器（网络中的实时主机）

ICMP 不是端口扫描，而是用于 ping 远程主机以检查主机是否已启动。当我们必须检查网络中的许多活动主机时，此扫描非常有用。它涉及向主机发送 ICMP ECHO 请求，如果该主机处于活动状态，它将返回 ICMP ECHO 答复。

![使用 ICMP 的端口扫描器](img/e580dd4b8fd50fb1426e8eab48b90815.png)

上述发送ICMP请求的过程也称为ping扫描，它是由操作系统的`ping`命令提供的。

## Ping 扫描的概念

实际上，从某种意义上说，ping 扫描也称为 ping 扫描。唯一的区别是 ping 扫描是在特定网络范围内查找多台计算机可用性的过程。例如，假设我们要测试完整的IP地址列表，那么使用ping扫描，即操作系统的`ping`命令，一一扫描IP地址将非常耗时。这就是为什么我们需要使用 ping 扫描脚本。以下是使用 ping 扫描查找活动主机的 Python 脚本 -
```python
import os
import platform

from datetime import datetime
net = input("Enter the Network Address: ")
net1= net.split('.')
a = '.'

net2 = net1[0] + a + net1[1] + a + net1[2] + a
st1 = int(input("Enter the Starting Number: "))
en1 = int(input("Enter the Last Number: "))
en1 = en1 + 1
oper = platform.system()

if (oper == "Windows"):
   ping1 = "ping -n 1 "
elif (oper == "Linux"):
   ping1 = "ping -c 1 "
else :
   ping1 = "ping -c 1 "
t1 = datetime.now()
print ("Scanning in Progress:")

for ip in range(st1,en1):
   addr = net2 + str(ip)
   comm = ping1 + addr
   response = os.popen(comm)

   for line in response.readlines():
      if(line.count("TTL")):
         break
      if (line.count("TTL")):
         print (addr, "--> Live")

t2 = datetime.now()
total = t2 - t1
print ("Scanning completed in: ",total)
```

上面的脚本分为三个部分。它首先选择要进行 ping 扫描扫描的 IP 地址范围，并将其分成几部分。接下来是使用该功能，该功能会根据操作系统选择进行 ping 扫描的命令，最后给出有关主机的响应以及完成扫描过程所需的时间。

### 输出

上面的脚本生成以下输出 -
```
Enter the Network Address: 127.0.0.1
Enter the Starting Number: 1
Enter the Last Number: 100

Scanning in Progress:
Scanning completed in: 0:00:02.711155
```

上面的输出显示没有实时端口，因为防火墙已打开并且 ICMP 入站设置也已禁用。更改这些设置后，我们可以获得输出中提供的 1 到 100 范围内的实时端口列表。

## 使用 TCP 扫描的端口扫描器

要建立 TCP 连接，主机必须执行三次握手。请按照以下步骤执行操作 -

**步骤 1 - 设置了 SYN 标志的数据包**

在此步骤中，尝试启动连接的系统以设置了 SYN 标志的数据包开始。

**步骤 2 - 设置了 SYN-ACK 标志的数据包**

在此步骤中，目标系统返回带有 SYN 和 ACK 标志集的数据包。

**步骤 3 - 设置了 ACK 标志的数据包**

最后，发起系统将向原始目标系统返回一个设置了 ACK 标志的数据包。

然而，这里出现的问题是，如果我们可以使用 ICMP 回显请求和回复方法（ping 扫描扫描仪）进行端口扫描，那么为什么我们需要 TCP 扫描？其背后的主要原因是，假设如果我们关闭 ICMP ECHO 回复功能或对 ICMP 数据包使用防火墙，则 ping 扫描扫描器将无法工作，我们需要 TCP 扫描。
```python
import socket
from datetime import datetime
net = input("Enter the IP address: ")
net1 = net.split('.')
a = '.'

net2 = net1[0] + a + net1[1] + a + net1[2] + a
st1 = int(input("Enter the Starting Number: "))
en1 = int(input("Enter the Last Number: "))
en1 = en1 + 1
t1 = datetime.now()

def scan(addr):
   s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
   socket.setdefaulttimeout(1)
   result = s.connect_ex((addr,135))
   if result == 0:
      return 1
   else :
      return 0

def run1():
   for ip in range(st1,en1):
      addr = net2 + str(ip)
      if (scan(addr)):
         print (addr , "is live")

run1()
t2 = datetime.now()
total = t2 - t1
print ("Scanning completed in: " , total)
```

上面的脚本分为三个部分。它通过将 IP 地址分成几部分来选择要进行 ping 扫描扫描的 IP 地址范围。接下来是使用扫描地址的函数，该函数进一步使用套接字。随后，它会给出有关主机的响应以及完成扫描过程所需的时间。`result=s.connect_ex((addr,135))`语句返回错误指示符。如果操作成功，则错误指示符为 0，否则为`errno`变量的值。这里，我们使用135端口；该扫描仪适用于 Windows 系统。另一个可用的端口是 445 (Microsoft-DSActive Directory)，通常是开放的。

### 输出

上面的脚本生成以下输出 -
```
Enter the IP address: 127.0.0.1
Enter the Starting Number: 1
Enter the Last Number: 10

127.0.0.1 is live
127.0.0.2 is live
127.0.0.3 is live
127.0.0.4 is live
127.0.0.5 is live
127.0.0.6 is live
127.0.0.7 is live
127.0.0.8 is live
127.0.0.9 is live
127.0.0.10 is live
Scanning completed in: 0:00:00.230025
```

## 用于提高效率的线程端口扫描器

正如我们在上述情况中所看到的，端口扫描可能非常慢。例如，您可以看到使用套接字端口扫描器扫描端口从 50 到 500 所花费的时间为 452.3990001678467。为了提高速度，我们可以使用线程。以下是使用线程的端口扫描器的示例 -
```python
import socket
import time
import threading

from queue import Queue
socket.setdefaulttimeout(0.25)
print_lock = threading.Lock()

target = input('Enter the host to be scanned: ')
t_IP = socket.gethostbyname(target)
print ('Starting scan on host: ', t_IP)

def portscan(port):
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   try:
      con = s.connect((t_IP, port))
      with print_lock:
         print(port, 'is open')
      con.close()
   except:
      pass

def threader():
   while True:
      worker = q.get()
      portscan(worker)
      q.task_done()

q = Queue()
startTime = time.time()

for x in range(100):
   t = threading.Thread(target = threader)
   t.daemon = True
   t.start()

for worker in range(1, 500):
   q.put(worker)

q.join()
print('Time taken:', time.time() - startTime)
```

在上面的脚本中，我们需要导入Python包中内置的`threading`模块。我们使用线程锁定概念`thread_lock = threading.Lock()`来避免一次多次修改。基本上，`threading.Lock()`将允许单个线程一次访问该变量。因此，不会发生双重修改。

稍后，我们定义一个`threader()`函数，该函数将从工作器`for`循环中获取工作（端口）。然后调用`portscan()`方法连接端口并打印结果。端口号作为参数传递。一旦任务完成，就会调用`q.task_done()`方法。

现在运行上面的脚本后，我们可以看到扫描 50 到 500 个端口的速度差异。仅花费了 1.3589999675750732 秒，远小于套接字端口扫描器扫描相同数量的 localhost 端口所花费的时间 452.3990001678467。

### 输出

上面的脚本生成以下输出 -
```
Enter the host to be scanned: localhost
Starting scan on host: 127.0.0.1
135 is open
445 is open
Time taken: 1.3589999675750732
```