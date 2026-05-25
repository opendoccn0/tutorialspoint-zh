# C# - 事件

* * *

**事件**是用户操作，例如按键、单击、鼠标移动等，或某些发生的事件，例如系统生成的通知。应用程序需要在事件发生时做出响应。例如，中断。事件用于进程间通信。

## 在事件中使用委托

事件在类中声明和引发，并使用同一类或其他类中的委托与事件处理程序关联。包含事件的类用于发布事件。这称为**发布者**类。接受此事件的其他一些类称为**订阅者**类。事件使用**发布者-订阅者**模型。

发布**者**是一个包含事件和委托定义的对象。事件委托关联也在此对象中定义。发布者类对象调用该事件并将其通知给其他对象。

订阅**者**是一个接受事件并提供事件处理程序的对象。发布者类中的委托调用订阅者类的方法（事件处理程序）。

## 声明事件

要在类中声明事件，首先必须将事件声明为委托类型：

```
public delegate string BoilerLogHandler(string str);

```

**然后，使用event**关键字声明事件-

```
event BoilerLogHandler BoilerEventLog;

```

前面的代码定义了一个名为*BoilerLogHandler*的委托和一个名为*BoilerEventLog 的*事件，该事件在引发该委托时调用该委托。

## 例子

[*现场演示*](http://tpcg.io/abO6Dv) *```
using System;

namespace SampleApp {
   public delegate string MyDel(string str);

   class EventProgram {
      event MyDel MyEvent;

      public EventProgram() {
         this.MyEvent += new MyDel(this.WelcomeUser);
      }
      public string WelcomeUser(string username) {
         return "Welcome " + username;
      }
      static void Main(string[] args) {
         EventProgram obj1 = new EventProgram();
         string result = obj1.MyEvent("Tutorials Point");
         Console.WriteLine(result);
      }
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Welcome Tutorials Point

```*