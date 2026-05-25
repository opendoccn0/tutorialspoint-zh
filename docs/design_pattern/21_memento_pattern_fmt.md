# 设计模式 - 纪念品模式

备忘录模式用于将对象的状态恢复到之前的状态。纪念品模式属于Behave模式类别。

## 执行

纪念品模式使用三个参与者类。备忘录包含要恢复的对象的状态。`Originator` 在 `Memento` 对象中创建并存储状态，`Caretaker` 对象负责从 `Memento` 恢复对象状态。我们创建了`Memento`、`Originator`和`CareTaker`类。

`MementoPatternDemo`，我们的演示类，将使用`CareTaker`和`Originator`对象来显示对象状态的恢复。

![纪念品模式 UML 图](img/109904c1488e0db9216d599b522c6afa.png)

## 步骤1

创建纪念品类。

`纪念品.java`

```java
public class Memento {
   private String state;

   public Memento(String state){
      this.state = state;
   }

   public String getState(){
      return state;
   }	
}
```

## 第2步

创建`Originator`类

`发起者.java`

```java
public class Originator {
   private String state;

   public void setState(String state){
      this.state = state;
   }

   public String getState(){
      return state;
   }

   public Memento saveStateToMemento(){
      return new Memento(state);
   }

   public void getStateFromMemento(Memento memento){
      state = memento.getState();
   }
}
```

## 步骤3

创建 `CareTaker` 类

`看护者.java`

```java
import java.util.ArrayList;
import java.util.List;

public class CareTaker {
   private List<Memento> mementoList = new ArrayList<Memento>();

   public void add(Memento state){
      mementoList.add(state);
   }

   public Memento get(int index){
      return mementoList.get(index);
   }
}
```

## 步骤4

使用`CareTaker`和`Originator`对象。

`MementoPatternDemo.java`

```java
public class MementoPatternDemo {
   public static void main(String[] args) {

      Originator originator = new Originator();
      CareTaker careTaker = new CareTaker();

      originator.setState("State #1");
      originator.setState("State #2");
      careTaker.add(originator.saveStateToMemento());

      originator.setState("State #3");
      careTaker.add(originator.saveStateToMemento());

      originator.setState("State #4");
      System.out.println("Current State: " + originator.getState());		

      originator.getStateFromMemento(careTaker.get(0));
      System.out.println("First saved State: " + originator.getState());
      originator.getStateFromMemento(careTaker.get(1));
      System.out.println("Second saved State: " + originator.getState());
   }
}
```

## 步骤5

验证输出。

```
Current State: State #4
First saved State: State #2
Second saved State: State #3
```