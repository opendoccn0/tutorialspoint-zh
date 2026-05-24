# Java 泛型 - 无界通配符

* * *

问号（？），代表通配符，代表泛型中的未知类型。有时，当可以使用 Object 类中提供的功能来实现方法或当代码独立于类型参数时，可以使用任何对象。

要声明无界通配符参数，请列出 ? 仅有的。

## 例子

以下示例说明了如何使用 extends 来指定无界通配符。

[*现场演示*](http://tpcg.io/EfzSTP) *```
package com.tutorialspoint;

import java.util.Arrays;
import java.util.List;

public class GenericsTester {
   public static void printAll(List<?> list) {
      for (Object item : list)
         System.out.println(item + " ");
   }

   public static void main(String args[]) {
      List<Integer> integerList = Arrays.asList(1, 2, 3);
      printAll(integerList);
      List<Double> doubleList = Arrays.asList(1.2, 2.3, 3.5);
      printAll(doubleList);
   }
}

```

这将产生以下结果 -

## 输出

```
1 
2 
3 
1.2 
2.3 
3.5 

```*