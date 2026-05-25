# Memcached - 清除数据

* * *

Memcached的**flush_all**命令用于从Memcached服务器中删除所有数据（键值对）。它接受一个名为**time**的可选参数，用于设置清除 Memcached 数据的时间。

## 句法

**Memcached flash_all**命令的基本语法如下所示 -

```
flush_all [time] [noreply]

```

上面的命令总是返回 OK。

### 例子

在下面的示例中，我们将一些数据存储到Memcached服务器中，然后清除所有数据。

```
set tutorialspoint 0 900 9
memcached
STORED
get tutorialspoint
VALUE tutorialspoint 0 9
memcached
END
flush_all
OK
get tutorialspoint
END

```

## 使用 Java 应用程序清除数据

要清除Memcached服务器中的数据，需要使用Memcached**刷新**方法。

### 例子

```
import net.spy.memcached.MemcachedClient;
public class MemcachedJava {
   public static void main(String[] args) {

     // Connecting to Memcached server on localhost
      MemcachedClient mcc = new MemcachedClient(new
      InetSocketAddress("127.0.0.1", 11211));
      System.out.println("Connection to server sucessfully");
      System.out.println("set status:"+mcc.set("count", 900, "5").isDone());

      // Get value from cache
      System.out.println("Get from Cache:"+mcc.get("count"));

      // now increase the stored value
      System.out.println("Increment value:"+mcc.incr("count", 2));

      // now decrease the stored value
      System.out.println("Decrement value:"+mcc.decr("count", 1));

      // now get the final stored value
      System.out.println("Get from Cache:"+mcc.get("count"));

      // now clear all this data
      System.out.println("Clear data:"+mcc.flush().isDone());
   }
}

```

### 输出

在编译和执行程序时，您会看到以下输出 -

```
Connection to server successfully
set status:true
Get from Cache:5
Increment value:7
Decrement value:6
Get from Cache:6
Clear data:true

```