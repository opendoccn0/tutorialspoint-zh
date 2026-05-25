# 设计模式-前端控制器模式

前端控制器设计模式用于提供集中式请求处理机制，以便所有请求都将由单个处理程序处理。该处理程序可以对请求进行身份验证/授权/日志记录或跟踪，然后将请求传递给相应的处理程序。以下是此类设计模式的实体。

*   **前端控制器** - 用于处理传入应用程序的各种请求（基于 Web/基于桌面）的单个处理程序。
*   **调度程序** - 前端控制器可以使用调度程序对象，该对象可以将请求调度到相应的特定处理程序。
*   **视图** - 视图是发出请求的对象。

## 执行

我们将创建一个`FrontController`和`Dispatcher`来分别充当前端控制器和调度程序。`HomeView`和`StudentView`代表可以向前端控制器发出请求的各种视图。

`FrontControllerPatternDemo`，我们的演示类，将使用`FrontController`来演示前端控制器设计模式。

![前端控制器模式 UML 图](img/81805dccfd5ff048c97d9931006e583a.png)

## 步骤1

创建视图。

*HomeView.java*

```java
public class HomeView {
   public void show(){
      System.out.println("Displaying Home Page");
   }
}
```

*StudentView.java*

```java
public class StudentView {
   public void show(){
      System.out.println("Displaying Student Page");
   }
}
```

## 步骤2

创建调度程序。

*Dispatcher.java*

```java
public class Dispatcher {
   private StudentView studentView;
   private HomeView homeView;

   public Dispatcher(){
      studentView = new StudentView();
      homeView = new HomeView();
   }

   public void dispatch(String request){
      if(request.equalsIgnoreCase("STUDENT")){
         studentView.show();
      }
      else{
         homeView.show();
      }	
   }
}
```

## 步骤3

创建前端控制器。

*FrontController.java*

```java
public class FrontController {

   private Dispatcher dispatcher;

   public FrontController(){
      dispatcher = new Dispatcher();
   }

   private boolean isAuthenticUser(){
      System.out.println("User is authenticated successfully.");
      return true;
   }

   private void trackRequest(String request){
      System.out.println("Page requested: " + request);
   }

   public void dispatchRequest(String request){
      //log each request
      trackRequest(request);

      //authenticate the user
      if(isAuthenticUser()){
         dispatcher.dispatch(request);
      }	
   }
}
```

## 步骤4

使用`FrontController`演示前端控制器设计模式。

*FrontControllerPatternDemo.java*

```java
public class FrontControllerPatternDemo {
   public static void main(String[] args) {

      FrontController frontController = new FrontController();
      frontController.dispatchRequest("HOME");
      frontController.dispatchRequest("STUDENT");
   }
}
```

## 步骤5

验证输出。

```
Page requested: HOME
User is authenticated successfully.
Displaying Home Page
Page requested: STUDENT
User is authenticated successfully.
Displaying Student Page
```