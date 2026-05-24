# 设计模式-单例模式

* * *

单例模式是Java中最简单的设计模式之一。这种类型的设计模式属于创建模式，因为该模式提供了创建对象的最佳方法之一。

此模式涉及一个类，该类负责创建一个对象，同时确保只创建单个对象。该类提供了一种访问其唯一对象的方法，可以直接访问该对象，而无需实例化该类的对象。

## 执行

我们将创建一个*SingleObject*类。*SingleObject*类的构造函数是私有的，并且有一个自身的静态实例。

*SingleObject*类提供了一个静态方法来向外界获取其静态实例。*SingletonPatternDemo*，我们的演示类将使用*SingleObject*类来获取*SingleObject*对象。

![单例模式 UML 图](img/9bd0b0a10c03c6ce3d66e9b69e28dcf6.png)

## 步骤1

创建一个单例类。

*SingleObject.java*

```
public class SingleObject {

   //create an object of SingleObject
   private static SingleObject instance = new SingleObject();

   //make the constructor private so that this class cannot be
   //instantiated
   private SingleObject(){}

   //Get the only object available
   public static SingleObject getInstance(){
      return instance;
   }

   public void showMessage(){
      System.out.println("Hello World!");
   }
}

```

## 第2步

从单例类中获取唯一的对象。

*SingletonPatternDemo.java*

```
public class SingletonPatternDemo {
   public static void main(String[] args) {

      //illegal construct
      //Compile Time Error: The constructor SingleObject() is not visible
      //SingleObject object = new SingleObject();

      //Get the only object available
      SingleObject object = SingleObject.getInstance();

      //show the message
      object.showMessage();
   }
}

```

## 步骤3

验证输出。

```
Hello World!

```