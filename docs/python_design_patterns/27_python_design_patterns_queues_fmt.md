# Python 设计模式 - 队列

队列是对象的集合，它定义了遵循 FIFO（快进快出）和 LIFO（后进先出）过程的简单数据结构。插入和删除操作称为`入队`和`出队`操作。

队列不允许随机访问它们包含的对象。

## 如何实现先进先出的程序？

以下程序有助于 FIFO 的实施 -

```python
import Queue

q = Queue.Queue()

#put items at the end of the queue
for x in range(4):
   q.put("item-" + str(x))

#remove items from the head of the queue
while not q.empty():
   print q.get()
```

### 输出

上述程序生成以下输出 -

![先进先出](img/f36172570e2b9d34d5560d081d72b105.png)

## 如何实施 LIFO 程序？

以下程序有助于实施 LIFO 程序 -

```python
import Queue

q = Queue.LifoQueue()

#add items at the head of the queue
for x in range(4):
   q.put("item-" + str(x))

#remove items from the head of the queue
while not q.empty():
   print q.get()
```

### 输出

上述程序生成以下输出 -

![后进](img/a8e838943b51266bee532ff5806f1ef4.png)

## 什么是优先队列？

优先级队列是一种容器数据结构，它管理一组具有有序键的记录，以提供对指定数据结构中具有最小或最大键的记录的快速访问。

### 如何实现优先级队列？

优先级队列的实现如下 -

```python
import Queue

class Task(object):
   def __init__(self, priority, name):
      self.priority = priority
      self.name = name

   def __cmp__(self, other):
      return cmp(self.priority, other.priority)

q = Queue.PriorityQueue()

q.put( Task(100, 'a not agent task') )
q.put( Task(5, 'a highly agent task') )
q.put( Task(10, 'an important task') )

while not q.empty():
   cur_task = q.get()
   print 'process task:', cur_task.name
```

### 输出

上述程序生成以下输出 -

![优先级队列](img/b68744a057a1860e89c312218cf6aa99.png)