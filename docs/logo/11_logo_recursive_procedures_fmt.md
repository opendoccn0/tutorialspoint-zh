# 徽标 - 递归过程

* * *

在递归过程中，过程内会出现过程的重复调用。让我们考虑以下代码 -

```
to spiral_recur :n
   if :n < 1 [stop]
   fd :n
   rt 20
   spiral_recur 0.95 * :n
end

```

过程`spiral_recur` 已从过程主体本身调用。下面的截图显示了代码的执行和输出。

![递归过程](img/5ddd3a6417c324c4d9cd128430f9af89.png)