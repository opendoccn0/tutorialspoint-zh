# 设计模式-观察者模式

当对象之间存在一对多关系时，使用观察者模式，例如，如果一个对象被修改，则将自动通知其依赖的对象。观察者模式属于Behave模式类别。

## 执行

观察者模式使用三个参与者类。主体、观察者和客户。主体是一个对象，具有将观察者附加到客户端对象和将观察者分离的方法。我们创建了一个抽象类`Observer`和一个扩展类`Observer`的具体类`Subject`。

`ObserverPatternDemo`，我们的演示类，将使用`Subject`和具体类对象来显示观察者模式的实际应用。

![观察者模式 UML 图](img/ce29c0d90468bc27887d30da4b477476.png)

## 步骤1

创建主题类。

*Subject.java*

```java
import java.util.ArrayList;
import java.util.List;

public class Subject {

   private List<Observer> observers = new ArrayList<Observer>();
   private int state;

   public int getState() {
      return state;
   }

   public void setState(int state) {
      this.state = state;
      notifyAllObservers();
   }

   public void attach(Observer observer){
      observers.add(observer);		
   }

   public void notifyAllObservers(){
      for (Observer observer : observers) {
         observer.update();
      }
   } 	
}
```

## 步骤2

创建观察者类。

*Observer.java*

```java
public abstract class Observer {
   protected Subject subject;
   public abstract void update();
}
```

## 步骤3

创建具体的观察者类。

*BinaryObserver.java*

```java
public class BinaryObserver extends Observer{

   public BinaryObserver(Subject subject){
      this.subject = subject;
      this.subject.attach(this);
   }

   @Override
   public void update() {
      System.out.println( "Binary String: " + Integer.toBinaryString( subject.getState() ) ); 
   }
}
```

*OctalObserver.java*

```java
public class OctalObserver extends Observer{

   public OctalObserver(Subject subject){
      this.subject = subject;
      this.subject.attach(this);
   }

   @Override
   public void update() {
     System.out.println( "Octal String: " + Integer.toOctalString( subject.getState() ) ); 
   }
}
```

*HexaObserver.java*

```java
public class HexaObserver extends Observer{

   public HexaObserver(Subject subject){
      this.subject = subject;
      this.subject.attach(this);
   }

   @Override
   public void update() {
      System.out.println( "Hex String: " + Integer.toHexString( subject.getState() ).toUpperCase() ); 
   }
}
```

## 步骤4

使用`Subject`和具体的观察者对象。

*ObserverPatternDemo.java*

```java
public class ObserverPatternDemo {
   public static void main(String[] args) {
      Subject subject = new Subject();

      new HexaObserver(subject);
      new OctalObserver(subject);
      new BinaryObserver(subject);

      System.out.println("First state change: 15");	
      subject.setState(15);
      System.out.println("Second state change: 10");	
      subject.setState(10);
   }
}
```

## 步骤5

验证输出。

```
First state change: 15
Hex String: F
Octal String: 17
Binary String: 1111
Second state change: 10
Hex String: A
Octal String: 12
Binary String: 1010
```