# 设计模式-桥接模式

当我们需要将抽象与其实现分离以便两者可以独立变化时，可以使用桥接。这种类型的设计模式属于结构模式，因为这种模式通过在实现类和抽象类之间提供桥梁结构来解耦它们。

这种模式涉及一个充当桥梁的接口，它使具体类的功能独立于接口实现者类。两种类型的类都可以在结构上进行更改，而不会相互影响。

我们通过以下示例演示桥接模式的使用，其中可以使用相同的抽象类方法但不同的桥接实现类以不同的颜色绘制圆。

## 执行

我们有一个`DrawAPI`接口，它充当桥梁实现者和具体类`RedCircle`、`GreenCircle`实现`DrawAPI`接口。`Shape`是一个抽象类，将使用`DrawAPI`的对象。`BridgePatternDemo`，我们的演示类将使用`Shape`类来绘制不同颜色的圆圈。

![桥接模式 UML 图](img/bd0c09c98420a7e47c36c873c5a84c05.png)

### 步骤1

创建桥实现者接口。

*DrawAPI.java*

```java
public interface DrawAPI {
   public void drawCircle(int radius, int x, int y);
}
```

### 步骤2

创建实现`DrawAPI`接口的具体桥实现类。

*RedCircle.java*

```java
public class RedCircle implements DrawAPI {
   @Override
   public void drawCircle(int radius, int x, int y) {
      System.out.println("Drawing Circle[ color: red, radius: " + radius + ", x: " + x + ", " + y + "]");
   }
}
```

*GreenCircle.java*

```java
public class GreenCircle implements DrawAPI {
   @Override
   public void drawCircle(int radius, int x, int y) {
      System.out.println("Drawing Circle[ color: green, radius: " + radius + ", x: " + x + ", " + y + "]");
   }
}
```

### 步骤3

使用`DrawAPI`接口创建一个抽象类`Shape`。

*Shape.java*

```java
public abstract class Shape {
   protected DrawAPI drawAPI;

   protected Shape(DrawAPI drawAPI){
      this.drawAPI = drawAPI;
   }
   public abstract void draw();	
}
```

### 步骤4

创建实现`Shape`接口的具体类。

*Circle.java*

```java
public class Circle extends Shape {
   private int x, y, radius;

   public Circle(int x, int y, int radius, DrawAPI drawAPI) {
      super(drawAPI);
      this.x = x;  
      this.y = y;  
      this.radius = radius;
   }

   public void draw() {
      drawAPI.drawCircle(radius,x,y);
   }
}
```

### 步骤5

使用`Shape`和`DrawAPI`类绘制不同颜色的圆圈。

*BridgePatternDemo.java*

```java
public class BridgePatternDemo {
   public static void main(String[] args) {
      Shape redCircle = new Circle(100,100, 10, new RedCircle());
      Shape greenCircle = new Circle(100,100, 10, new GreenCircle());

      redCircle.draw();
      greenCircle.draw();
   }
}
```

### 步骤6

验证输出。

```
Drawing Circle[ color: red, radius: 10, x: 100, 100]
Drawing Circle[  color: green, radius: 10, x: 100, 100]
```