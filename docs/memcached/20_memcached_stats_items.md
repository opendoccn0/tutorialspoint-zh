# Memcached - 统计项目

* * *

Memcached **stats items**命令用于获取按slab ID组织的项目统计信息，例如计数、年龄、驱逐等。

## 句法

**Memcached stats items**命令的基本语法如下所示 -

```
stats items

```

### 例子

```
stats items
STAT items:1:number 1
STAT items:1:age 7
STAT items:1:evicted 0
STAT items:1:evicted_nonzero 0
STAT items:1:evicted_time 0
STAT items:1:outofmemory 0
STAT items:1:tailrepairs 0
STAT items:1:reclaimed 0
STAT items:1:expired_unfetched 0
STAT items:1:evicted_unfetched 0
END

```