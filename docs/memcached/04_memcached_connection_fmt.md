# Memcached - 连接

## Telnet连接

要连接到 Memcached 服务器，您需要在 `HOST` 和 `PORT` 名称上使用 `telnet` 命令。

### 句法

Memcached `telnet` 命令的基本语法如下所示：

```
$telnet HOST PORT
```

这里，`HOST`和`PORT`分别是Memcached服务器正在执行的机器IP和端口号。

### 例子

以下示例演示如何连接到 Memcached 服务器并执行简单的 `set` 和 `get` 命令。假设Memcached服务器运行在主机`127.0.0.1`和端口`11211`上。

```
$telnet 127.0.0.1 11211
Trying 127.0.0.1...
Connected to 127.0.0.1.
Escape character is '^]'.
// now store some data and get it from memcached server
set tutorialspoint 0 900 9
memcached
STORED
get tutorialspoint
VALUE tutorialspoint 0 9
memcached
END
```

## 来自Java应用程序的连接

要从 java 程序连接 Memcached 服务器，您需要将 Memcached jar 添加到类路径中，如上一章所示。假设 Memcached 服务器在主机 `127.0.0.1` 和端口 `11211` 上运行。

### 例子

```
import net.spy.memcached.MemcachedClient;
public class MemcachedJava {
   public static void main(String[] args) {

      // Connecting to Memcached server on localhost
      MemcachedClient mcc = new MemcachedClient(new
      InetSocketAddress("127.0.0.1", 11211));
      System.out.println("Connection to server sucessfully");

      //not set data into memcached server
      System.out.println("set status:"+mcc.set("tutorialspoint", 900, "memcached").done);

      //Get value from cache
      System.out.println("Get from Cache:"+mcc.get("tutorialspoint"));
   }
}
```

### 输出

在编译和执行程序时，您会看到以下输出：

```
Connection to server successfully
set status:true
Get from Cache:memcached.
```

终端也可能显示很少的信息性消息，这些可以忽略。