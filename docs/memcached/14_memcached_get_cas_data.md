# Memcached - 获取 CAS 数据

* * *

Memcached **gets**命令用于获取带有 CAS token 的值。如果 Memcached 中不存在该键，则不会返回任何内容。

### 句法

**Memcached gets**命令的基本语法如下所示 -

```
get key

```

### 例子

```
set tutorialspoint 0 900 9
memcached
STORED
gets tutorialspoint
VALUE tutorialspoint 0 9 1
memcached
END

```

在这个例子中，我们使用tutorialspoint作为key，并在其中存储memcached，过期时间为900秒。

## 使用 Java 应用程序获取 CAS 数据

要从 Memcached 服务器获取 CAS 数据，您需要使用 Memcached **gets**方法。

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
      System.out.println("Get from Cache:"+mcc.gets("tutorialspoint"));
   }
}

```

### 输出

在编译和执行程序时，您会看到以下输出 -

```
Connection to server successfully
set status:true
Get from Cache:{CasValue 2/memcached}

```