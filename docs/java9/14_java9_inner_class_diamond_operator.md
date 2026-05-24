# Java 9 - 内部类钻石运算符

* * *

java 7 中引入了 Diamond 运算符，以使代码更具可读性，但它不能与匿名内部类一起使用。在java 9中，它也可以与匿名类一起使用，以简化代码并提高可读性。请考虑 Java 9 之前的以下代码。

## 测试器.java

[*现场演示*](http://tpcg.io/uXDYqC) *```
public class Tester {
   public static void main(String[] args) {
      Handler<Integer> intHandler = new Handler<Integer>(1) {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };
      intHandler.handle();
      Handler<? extends Number> intHandler1 = new Handler<Number>(2) {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };
      intHandler1.handle();
      Handler<?> handler = new Handler<Object>("test") {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };
      handler.handle();    
   }  
}
abstract class Handler<T> {
   public T content;

   public Handler(T content) {
      this.content = content; 
   }

   abstract void handle();
}

```

### 输出

```
1
2
Test

```

在 Java 9 中，我们可以将 <> 运算符与匿名类一起使用，如下所示。

## 测试器.java

```
public class Tester {
   public static void main(String[] args) {
      Handler<Integer> intHandler = new Handler<>(1) {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };
      intHandler.handle();
      Handler<? extends Number> intHandler1 = new Handler<>(2) {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };
      intHandler1.handle();
      Handler<?> handler = new Handler<>("test") {
         @Override
         public void handle() {
            System.out.println(content);
         }
      };

      handler.handle();    
   }  
}

abstract class Handler<T> {
   public T content;

   public Handler(T content) {
      this.content = content; 
   }

   abstract void handle();
}

```

### 输出

```
1
2
Test

```*