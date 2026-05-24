# Java 泛型 - 无强制转换

* * *

不允许转换为参数化类型，除非它是由无界通配符参数化的。

```
Box<Integer> integerBox = new Box<Integer>();
Box<Number> numberBox = new Box<Number>();
//Compiler Error: Cannot cast from Box<Number> to Box<Integer>
integerBox = (Box<Integer>)numberBox;

```

为了达到同样的目的，可以使用无限制的通配符。

```
private static void add(Box<?> box) {
   Box<Integer> integerBox = (Box<Integer>)box;
}

```