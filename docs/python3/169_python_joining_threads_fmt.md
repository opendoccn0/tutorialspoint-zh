# Python - 加入线程

## 句法

```
thread.join(timeout)
```

## 参数

*   `timeout` - 它应该是一个浮点数，指定线程被阻塞的超时时间。

`join()` 方法始终返回 `None`。您必须在 `join()` 之后调用 `is_alive()` 来确定是否发生超时 - 如果线程仍然存在，则 `join()` 调用超时。当超时参数不存在或为 `None` 时，操作将阻塞，直到线程终止。

一个线程可以被连接多次。

## 例子

```
thread1.start()
thread2.start()
thread1.join()
thread2.join()
```

## is_alive() 方法

该方法返回线程是否存活。它在调用 `run()` 方法之前和 `run()` 方法终止之后返回 `True`。