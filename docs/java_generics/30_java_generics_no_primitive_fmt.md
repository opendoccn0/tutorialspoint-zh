# Java 泛型 - 无原始类型

---

使用泛型时，原始类型不能作为类型参数传递。在下面给出的示例中，如果我们将 `int` 基元类型传递给 `box` 类，那么编译器会抱怨。为了缓解这种情况，我们需要传递 `Integer` 对象而不是 `int` 基本类型。

## 例子

```java
package com.tutorialspoint;

public class GenericsTester {
   public static void main(String[] args) {
      Box<Integer> integerBox = new Box<Integer>();

//compiler errror
      //ReferenceType
      //- Syntax error, insert "Dimensions" to complete
      ReferenceType
      //Box<int> stringBox = new Box<int>();

      integerBox.add(new Integer(10));
      printBox(integerBox);
   }

   private static void printBox(Box box) {
      System.out.println("Value: " + box.get());
   }  
}

class Box<T> {
   private T t;

   public void add(T t) {
      this.t = t;
   }

   public T get() {
      return t;
   }   
}
```

这将产生以下结果 -

## 输出

```
Value: 10
```