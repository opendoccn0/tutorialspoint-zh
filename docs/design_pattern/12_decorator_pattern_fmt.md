# 设计模式 - 装饰模式

装饰器模式允许用户向现有对象添加新功能而不改变其结构。这种类型的设计模式属于结构模式，因为该模式充当现有类的包装器。

此模式创建一个装饰器类，它包装原始类并提供附加功能，保持类方法签名完整。

我们通过以下示例演示装饰器模式的使用，其中我们将用某种颜色装饰形状而不改变形状类。

## 执行

我们将创建一个`Shape`接口和实现`Shape`接口的具体类。然后我们将创建一个抽象装饰器类`ShapeDecorator`实现`Shape`接口并以`Shape`对象作为其实例变量。

`RedShapeDecorator`是实现`ShapeDecorator`的具体类。

`DecoratorPatternDemo`，我们的演示类将使用`RedShapeDecorator`来装饰`Shape`对象。

![装饰器模式 UML 图](img/3a331f1fc4d79bc4cca5c285fb27c6fa.png)

## 步骤1

创建一个界面。

`Shape.java`

```java
public interface Shape {
   void draw();
}
```

## 步骤2

创建实现相同接口的具体类。

`Rectangle.java`

```java
public class Rectangle implements Shape {

   @Override
   public void draw() {
      System.out.println("Shape: Rectangle");
   }
}
```

`Circle.java`

```java
public class Circle implements Shape {

   @Override
   public void draw() {
      System.out.println("Shape: Circle");
   }
}
```

## 步骤3

创建实现`Shape`接口的抽象装饰器类。

`ShapeDecorator.java`

```java
public abstract class ShapeDecorator implements Shape {
   protected Shape decoratedShape;

   public ShapeDecorator(Shape decoratedShape){
      this.decoratedShape = decoratedShape;
   }

   public void draw(){
      decoratedShape.draw();
   }	
}
```

## 步骤4

创建扩展`ShapeDecorator`类的具体装饰器类。

`RedShapeDecorator.java`

```java
public class RedShapeDecorator extends ShapeDecorator {

   public RedShapeDecorator(Shape decoratedShape) {
      super(decoratedShape);		
   }

   @Override
   public void draw() {
      decoratedShape.draw();	       
      setRedBorder(decoratedShape);
   }

   private void setRedBorder(Shape decoratedShape){
      System.out.println("Border Color: Red");
   }
}
```

## 步骤5

使用`RedShapeDecorator`来装饰`Shape`对象。

`DecoratorPatternDemo.java`

```java
public class DecoratorPatternDemo {
   public static void main(String[] args) {

      Shape circle = new Circle();

      Shape redCircle = new RedShapeDecorator(new Circle());

      Shape redRectangle = new RedShapeDecorator(new Rectangle());
      System.out.println("Circle with normal border");
      circle.draw();

      System.out.println("\nCircle of red border");
      redCircle.draw();

      System.out.println("\nRectangle of red border");
      redRectangle.draw();
   }
}
```

## 步骤6

验证输出。

```
Circle with normal border
Shape: Circle

Circle of red border
Shape: Circle
Border Color: Red

Rectangle of red border
Shape: Rectangle
Border Color: Red
```