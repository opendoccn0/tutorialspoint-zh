# Java 8 - 默认方法

Java 8 引入了接口中默认方法实现的新概念。添加此功能是为了向后兼容，以便可以使用旧接口来利用 Java 8 的 `lambda` 表达式功能。

例如，`List` 或 `Collection` 接口没有 `forEach` 方法声明。因此，添加这样的方法只会破坏集合框架的实现。Java 8引入了默认方法，使得`List`/`Collection`接口可以有`forEach`方法的默认实现，而实现这些接口的类不需要实现相同的方法。

## 句法

```java
public interface vehicle {

   default void print() {
      System.out.println("I am a vehicle!");
   }
}
```

## 多重默认

对于接口中的默认函数，一个类可能会实现两个具有相同默认方法的接口。以下代码解释了如何解决这种歧义。

```java
public interface vehicle {

   default void print() {
      System.out.println("I am a vehicle!");
   }
}

public interface fourWheeler {

   default void print() {
      System.out.println("I am a four wheeler!");
   }
}
```

第一个解决方案是创建一个自己的方法来覆盖默认实现。

```java
public class car implements vehicle, fourWheeler {

   public void print() {
      System.out.println("I am a four wheeler car vehicle!");
   }
}
```

第二种解决方案是使用 `super` 调用指定接口的默认方法。

```java
public class car implements vehicle, fourWheeler {

   public void print() {
      vehicle.super.print();
   }
}
```

## 静态默认方法

从 Java 8 开始，接口还可以具有静态帮助器方法。

```java
public interface vehicle {

   default void print() {
      System.out.println("I am a vehicle!");
   }

   static void blowHorn() {
      System.out.println("Blowing horn!!!");
   }
}
```

## 默认方法示例

使用您选择的任何编辑器（例如 `C:\> JAVA`）创建以下 Java 程序。

### Java8Tester.java

[现场演示](http://tpcg.io/xYtZNn)

```java
public class Java8Tester {

   public static void main(String args[]) {
      Vehicle vehicle = new Car();
      vehicle.print();
   }
}

interface Vehicle {

   default void print() {
      System.out.println("I am a vehicle!");
   }

   static void blowHorn() {
      System.out.println("Blowing horn!!!");
   }
}

interface FourWheeler {

   default void print() {
      System.out.println("I am a four wheeler!");
   }
}

class Car implements Vehicle, FourWheeler {

   public void print() {
      Vehicle.super.print();
      FourWheeler.super.print();
      Vehicle.blowHorn();
      System.out.println("I am a car!");
   }
}
```

### 验证结果

使用`javac`编译器编译该类，如下所示：

```bash
C:\JAVA>javac Java8Tester.java
```

现在运行 `Java8Tester`，如下所示：

```bash
C:\JAVA>java Java8Tester
```

它应该产生以下输出：

```
I am a vehicle!
I am a four wheeler!
Blowing horn!!!
I am a car!
```