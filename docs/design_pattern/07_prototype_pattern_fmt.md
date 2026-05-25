# 设计模式 - 原型模式

原型模式是指在考虑性能的同时创建重复对象。这种类型的设计模式属于创建模式，因为该模式提供了创建对象的最佳方法之一。

该模式涉及实现一个原型接口，该接口告诉我们创建当前对象的克隆。当直接创建对象成本较高时，使用此模式。例如，在昂贵的数据库操作之后要创建一个对象。我们可以缓存该对象，在下一个请求时返回其克隆，并在需要时更新数据库，从而减少数据库调用。

## 执行

我们将创建一个抽象类`Shape`和扩展`Shape`类的具体类。下一步定义`ShapeCache`类，它将形状对象存储在`哈希表`中，并在请求时返回其克隆。

`PrototypPatternDemo`，我们的演示类将使用`ShapeCache`类来获取`Shape`对象。

![原型模式 UML 图](img/9d8ea4730f2a4a27750dfd01de668cab.png)

## 步骤1

创建一个实现`Clonable`接口的抽象类。

`形状.java`

```java
public abstract class Shape implements Cloneable {

   private String id;
   protected String type;

   abstract void draw();

   public String getType(){
      return type;
   }

   public String getId() {
      return id;
   }

   public void setId(String id) {
      this.id = id;
   }

   public Object clone() {
      Object clone = null;

      try {
         clone = super.clone();

      } catch (CloneNotSupportedException e) {
         e.printStackTrace();
      }

      return clone;
   }
}
```

## 步骤2

创建扩展上述类的具体类。

`矩形.java`

```java
public class Rectangle extends Shape {

   public Rectangle(){
     type = "Rectangle";
   }

   @Override
   public void draw() {
      System.out.println("Inside Rectangle::draw() method.");
   }
}
```

`方形.java`

```java
public class Square extends Shape {

   public Square(){
     type = "Square";
   }

   @Override
   public void draw() {
      System.out.println("Inside Square::draw() method.");
   }
}
```

`圆.java`

```java
public class Circle extends Shape {

   public Circle(){
     type = "Circle";
   }

   @Override
   public void draw() {
      System.out.println("Inside Circle::draw() method.");
   }
}
```

## 步骤3

创建一个类以从数据库获取具体类并将它们存储在`Hashtable`中。

`ShapeCache.java`

```java
import java.util.Hashtable;

public class ShapeCache {

   private static Hashtable<String, Shape> shapeMap  = new Hashtable<String, Shape>();

   public static Shape getShape(String shapeId) {
      Shape cachedShape = shapeMap.get(shapeId);
      return (Shape) cachedShape.clone();
   }

   // for each shape run database query and create shape
   // shapeMap.put(shapeKey, shape);
   // for example, we are adding three shapes

   public static void loadCache() {
      Circle circle = new Circle();
      circle.setId("1");
      shapeMap.put(circle.getId(),circle);

      Square square = new Square();
      square.setId("2");
      shapeMap.put(square.getId(),square);

      Rectangle rectangle = new Rectangle();
      rectangle.setId("3");
      shapeMap.put(rectangle.getId(), rectangle);
   }
}
```

## 步骤4

`PrototypePatternDemo`使用`ShapeCache`类来获取存储在`Hashtable`中的形状的克隆。

`原型模式演示.java`

```java
public class PrototypePatternDemo {
   public static void main(String[] args) {
      ShapeCache.loadCache();

      Shape clonedShape = (Shape) ShapeCache.getShape("1");
      System.out.println("Shape : " + clonedShape.getType());		

      Shape clonedShape2 = (Shape) ShapeCache.getShape("2");
      System.out.println("Shape : " + clonedShape2.getType());		

      Shape clonedShape3 = (Shape) ShapeCache.getShape("3");
      System.out.println("Shape : " + clonedShape3.getType());		
   }
}
```

## 步骤5

验证输出。

```
Shape : Circle
Shape : Square
Shape : Rectangle
```