# 设计模式-状态模式

在状态模式中，类`Behave`根据其状态而变化。这种类型的设计模式属于`Behave`模式。

在状态模式中，我们创建表示各种状态的对象和一个上下文对象，该对象的`Behave`随着其状态对象的变化而变化。

## 执行

我们将创建一个定义操作的`State`接口和实现`State`接口的具体状态类。`Context`是一个带有`State`的类。

`StatePatternDemo`，我们的演示类，将使用`Context`和状态对象来演示基于其所处状态类型的`Context` `Behave`的变化。

![状态模式 UML 图](img/afb4ed74b39d88c755c6193fdd55779c.png)

## 步骤1

创建一个界面。

`状态.java`

```java
public interface State {
   public void doAction(Context context);
}
```

## 步骤2

创建实现相同接口的具体类。

`启动状态.java`

```java
public class StartState implements State {

   public void doAction(Context context) {
      System.out.println("Player is in start state");
      context.setState(this);	
   }

   public String toString(){
      return "Start State";
   }
}
```

`停止状态.java`

```java
public class StopState implements State {

   public void doAction(Context context) {
      System.out.println("Player is in stop state");
      context.setState(this);	
   }

   public String toString(){
      return "Stop State";
   }
}
```

## 步骤3

创建`上下文`类。

`上下文.java`

```java
public class Context {
   private State state;

   public Context(){
      state = null;
   }

   public void setState(State state){
      this.state = state;		
   }

   public State getState(){
      return state;
   }
}
```

## 步骤4

使用`上下文`来查看`状态`更改时`Behave`的变化。

`状态模式演示.java`

```java
public class StatePatternDemo {
   public static void main(String[] args) {
      Context context = new Context();

      StartState startState = new StartState();
      startState.doAction(context);

      System.out.println(context.getState().toString());

      StopState stopState = new StopState();
      stopState.doAction(context);

      System.out.println(context.getState().toString());
   }
}
```

## 步骤5

验证输出。

```
Player is in start state
Start State
Player is in stop state
Stop State
```