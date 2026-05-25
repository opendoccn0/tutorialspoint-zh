# Commons Collections - OrderedMap 接口

`OrderedMap` 是地图的新接口，用于保留添加元素的顺序。`LinkedMap` 和 `ListOrderedMap` 是两个可用的实现。该接口支持 `Map` 的迭代器，并允许在 `Map` 中向前或向后两个方向进行迭代。下面的例子说明了同样的情况。

## MapIterator 接口示例

`OrderedMapTester.java` 的示例如下 -

```java
import org.apache.commons.collections4.OrderedMap;
import org.apache.commons.collections4.map.LinkedMap;

public class OrderedMapTester {
   public static void main(String[] args) {
      OrderedMap<String, String> map = new LinkedMap<String, String>();
      map.put("One", "1");
      map.put("Two", "2");
      map.put("Three", "3");

      System.out.println(map.firstKey());
      System.out.println(map.nextKey("One"));
      System.out.println(map.nextKey("Two"));
   }
}
```

## 输出

结果如下 -

```
One
Two
Three
```