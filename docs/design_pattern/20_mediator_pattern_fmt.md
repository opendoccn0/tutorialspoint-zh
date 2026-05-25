# 设计模式——中介者模式

中介者模式用于降低多个对象或类之间的通信复杂性。该模式提供了一个中介类，它通常处理不同类之间的所有通信，并通过松散耦合支持轻松维护代码。中介模式属于Behave模式类别。

## 执行

我们通过聊天室的示例来演示中介模式，其中多个用户可以向聊天室发送消息，并且聊天室有责任向所有用户显示消息。我们创建了两个类`ChatRoom`和`User`。`User`对象将使用`ChatRoom`方法来共享他们的消息。

`MediatorPatternDemo`将使用`User`对象来显示它们之间的通信。

![中介者模式 UML 图](img/74bf96b861f45cca9fe7cd103e1da996.png)

## 步骤1

创建中介类。

`ChatRoom.java`

```java
import java.util.Date;

public class ChatRoom {
   public static void showMessage(User user, String message){
      System.out.println(new Date().toString() + " [" + user.getName() + "] : " + message);
   }
}
```

## 步骤2

创建用户类别。

`User.java`

```java
public class User {
   private String name;

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }

   public User(String name){
      this.name  = name;
   }

   public void sendMessage(String message){
      ChatRoom.showMessage(this,message);
   }
}
```

## 步骤3

使用`User`对象来显示他们之间的通信。

`MediatorPatternDemo.java`

```java
public class MediatorPatternDemo {
   public static void main(String[] args) {
      User robert = new User("Robert");
      User john = new User("John");

      robert.sendMessage("Hi! John!");
      john.sendMessage("Hello! Robert!");
   }
}
```

## 步骤4

验证输出。

```
Thu Jan 31 16:05:46 IST 2013 [Robert] : Hi! John!
Thu Jan 31 16:05:46 IST 2013 [John] : Hello! Robert!
```