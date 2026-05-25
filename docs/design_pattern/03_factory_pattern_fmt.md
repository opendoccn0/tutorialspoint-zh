# 设计模式-工厂模式

工厂模式是Java中最常用的设计模式之一。这种类型的设计模式属于创建模式，因为该模式提供了创建对象的最佳方法之一。

在工厂模式中，我们创建对象而不将创建逻辑暴露给客户端，并使用公共接口引用新创建的对象。

## 执行

我们将创建一个`Shape`接口和实现`Shape`接口的具体类。下一步将定义工厂类`ShapeFactory`。

`FactoryPatternDemo`，我们的演示类将使用`ShapeFactory`来获取`Shape`对象。它将信息（`CIRCLE` / `RECTANGLE` / `SQUARE`）传递给`ShapeFactory`以获取它需要的对象类型。

![工厂模式 UML 图](img/7c2e52a3124ab15d14c93d08eae72fde.png)

## 步骤1

创建一个界面。

`形状.java`

```java
public interface Shape {
   void draw();
}
```

## 第2步

创建实现相同接口的具体类。

`矩形.java`

```java
public class Rectangle implements Shape {

   @Override
   public void draw() {
      System.out.println("Inside Rectangle::draw() method.");
   }
}
```

`方形.java`

```java
public class Square implements Shape {

   @Override
   public void draw() {
      System.out.println("Inside Square::draw() method.");
   }
}
```

`圆.java`

```java
public class Circle implements Shape {

   @Override
   public void draw() {
      System.out.println("Inside Circle::draw() method.");
   }
}
```

## 步骤3

创建一个工厂，根据给定的信息生成具体类的对象。

`ShapeFactory.java`

```java
public class ShapeFactory {

   //use getShape method to get object of type shape 
   public Shape getShape(String shapeType){
      if(shapeType == null){
         return null;
      }		
      if(shapeType.equalsIgnoreCase("CIRCLE")){
         return new Circle();

      } else if(shapeType.equalsIgnoreCase("RECTANGLE")){
         return new Rectangle();

      } else if(shapeType.equalsIgnoreCase("SQUARE")){
         return new Square();
      }

      return null;
   }
}
```

## 步骤4

使用工厂通过传递类型等信息来获取具体类的对象。

`FactoryPatternDemo.java`

```java
public class FactoryPatternDemo {

   public static void main(String[] args) {
      ShapeFactory shapeFactory = new ShapeFactory();

      //get an object of Circle and call its draw method.
      Shape shape1 = shapeFactory.getShape("CIRCLE");

      //call draw method of Circle
      shape1.draw();

      //get an object of Rectangle and call its draw method.
      Shape shape2 = shapeFactory.getShape("RECTANGLE");

      //call draw method of Rectangle
      shape2.draw();

      //get an object of Square and call its draw method.
      Shape shape3 = shapeFactory.getShape("SQUARE");

      //call draw method of square
      shape3.draw();
   }
}
```

## 步骤5

验证输出。

```
Inside Circle::draw() method.
Inside Rectangle::draw() method.
Inside Square::draw() method.
```