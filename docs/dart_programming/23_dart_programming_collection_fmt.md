# Dart 编程 - 集合

与其他编程语言不同，Dart 不支持数组。Dart 集合可用于复制数组等数据结构。`dart:core` 库和其他类在 Dart 脚本中启用 Collection 支持。

Dart 集合基本上可以分为：

| 编号 | Dart 集合及说明 |
| :--- | :--- |
| 1 | [列表](/dart_programming/dart_programming_collection_list.htm) 列表只是一组有序的对象。`dart:core` 库提供了 `List` 类，可以创建和操作列表。
    *   **固定长度列表** - 列表的长度不能在运行时更改。
    *   **可增长列表** - 列表的长度可以在运行时更改。 |
| 2 | [Set](/dart_programming/dart_programming_collection_set.htm) Set 表示对象的集合，其中每个对象只能出现一次。`dart:core` 库提供了 `Set` 类来实现相同的功能。 |
| 3 | [Map](/dart_programming/dart_programming_collection_maps.htm) Map 对象是一个简单的键/值对。映射中的键和值可以是任何类型。Map 是一个动态集合。换句话说，Map 可以在运行时增长和缩小。`dart:core` 库中的 `Map` 类提供了同样的支持。 |
| 4 | [Queue](/dart_programming/dart_programming_collection_queue.htm) 队列是一个可以在两端进行操作的集合。当您想要构建先进先出的集合时，队列非常有用。简单来说，队列是从一端插入数据，从另一端删除数据。这些值按照插入顺序删除/读取。 |

## 迭代集合

`dart:core` 库中的 `Iterator` 类可以轻松进行集合遍历。每个集合都有一个 `iterator` 属性。该属性返回一个指向集合中对象的迭代器。

### 例子

以下示例说明了使用迭代器对象遍历集合。

[现场演示](http://tpcg.io/wIGzUf)

```dart
import 'dart:collection';

void main() {
   Queue numQ = new Queue();
   numQ.addAll([100, 200, 300]);
   Iterator i = numQ.iterator;

   while(i.moveNext()) {
      print(i.current);
   }
}
```

`moveNext()` 函数返回一个布尔值，指示是否有后续条目。`Iterator` 对象的 `current` 属性返回迭代器当前指向的对象的值。

该程序应产生以下输出：

```
100
200
300
```