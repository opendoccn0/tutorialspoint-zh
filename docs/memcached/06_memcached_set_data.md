# Memcached - 设置数据

* * *

Memcached **set**命令用于为新的或现有的键设置新值。

### 句法

**Memcached set**命令的基本语法如下所示 -

```
set key flags exptime bytes [noreply] 
value 

```

语法中的关键字如下所述 -

*   **key** - 这是从 Memcached 存储和检索数据的键的名称。

*   **flags** - 它是服务器与用户提供的数据一起存储的 32 位无符号整数，并在检索项目时与数据一起返回。

*   **exptime** - 过期时间（以秒为单位）。0 表示无延迟。如果 exptime 超过 30 天，Memcached 将其用作过期的 UNIX 时间戳。

*   **bytes** - 数据块中需要存储的字节数。这是需要存储在Memcached 中的数据的长度。

*   **noreply (可选)** - 这是一个参数，通知服务器不要发送任何回复。

*   **value** - 这是需要存储的数据。使用上述选项执行命令后，需要在新行中传递数据。

### 输出

命令的输出如下所示 -

```
STORED

```

*   **STORED**表示成功。

*   **ERROR**表示保存数据时语法错误或错误。

### 例子

在下面的示例中，我们使用tutorialspoint作为键，并在其中设置值Memcached，过期时间为900秒。

```
set tutorialspoint 0 900 9
memcached
STORED
get tutorialspoint
VALUE tutorialspoint 0 9
Memcached
END

```

## 使用 Java 应用程序设置数据

要在 Memcached 服务器中设置密钥，需要使用 Memcached **set**方法。

### 例子

```
import net.spy.memcached.MemcachedClient;
public class MemcachedJava {
   public static void main(String[] args) {

      // Connecting to Memcached server on localhost
      MemcachedClient mcc = new MemcachedClient(new
      InetSocketAddress("127.0.0.1", 11211));
      System.out.println("Connection to server sucessfully");
      System.out.println("set status:"+mcc.set("tutorialspoint", 900, "memcached").done);

      // Get value from cache
      System.out.println("Get from Cache:"+mcc.get("tutorialspoint"));
   }
}

```

### 输出

在编译和执行程序时，您会看到以下输出 -

```
Connection to server successfully
set status:true
Get from Cache:memcached

```