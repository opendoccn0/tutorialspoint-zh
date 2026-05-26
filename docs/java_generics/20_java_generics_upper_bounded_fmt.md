# Java 泛型 - 上界通配符

问号（`?`），代表通配符，代表泛型中的未知类型。有时您可能想要限制允许传递给类型参数的类型种类。例如，对数字进行操作的方法可能只想接受 `Number` 或其子类的实例。

要声明上限通配符参数，请列出 `?`，后跟 `extends` 关键字，然后是其上限。

## 例子

以下示例说明了如何使用 `extends` 来指定上限通配符。

[现场演示](http://tpcg.io/8190w7)

```java
package com.tutorialspoint;

import java.util.Arrays;
import java.util.List;

public class GenericsTester {

   public static double sum(List<? extends Number> numberlist) {
      double sum = 0.0;
      for (Number n : numberlist) sum += n.doubleValue();
      return sum;
   }

   public static void main(String args[]) {
      List<Integer> integerList = Arrays.asList(1, 2, 3);
      System.out.println("sum = " + sum(integerList));

      List<Double> doubleList = Arrays.asList(1.2, 2.3, 3.5);
      System.out.println("sum = " + sum(doubleList));
   }
}
```

这将产生以下结果 -

## 输出

```
sum = 6.0
sum = 7.0
```