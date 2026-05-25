# C# - 匿名方法

我们讨论过委托用于引用与委托具有相同签名的任何方法。换句话说，您可以使用该委托对象来调用可由委托引用的方法。

**匿名方法**提供了一种将代码块作为委托参数传递的技术。匿名方法是没有名称，只有主体的方法。

您无需在匿名方法中指定返回类型；它是从方法体内的 `return` 语句推断出来的。

## 编写匿名方法

匿名方法是在创建委托实例时使用 `delegate` 关键字来声明的。例如，

```csharp
delegate void NumberChanger(int n);
...
NumberChanger nc = delegate(int x) {
   Console.WriteLine("Anonymous Method: {0}", x);
};
```

代码块 `Console.WriteLine("Anonymous Method: {0}", x);` 是匿名方法的主体。

可以使用匿名方法和命名方法以相同的方式调用委托，即将方法参数传递给委托对象。

例如，

```csharp
nc(10);
```

## 例子

下面的例子演示了这个概念 -

[现场演示](http://tpcg.io/SLDeb5)

```csharp
using System;

delegate void NumberChanger(int n);
namespace DelegateAppl {
   class TestDelegate {
      static int num = 10;

      public static void AddNum(int p) {
         num += p;
         Console.WriteLine("Named Method: {0}", num);
      }
      public static void MultNum(int q) {
         num *= q;
         Console.WriteLine("Named Method: {0}", num);
      }
      public static int getNum() {
         return num;
      }
      static void Main(string[] args) {
         //create delegate instances using anonymous method
         NumberChanger nc = delegate(int x) {
            Console.WriteLine("Anonymous Method: {0}", x);
         };

         //calling the delegate using the anonymous method 
         nc(10);

         //instantiating the delegate using the named methods 
         nc =  new NumberChanger(AddNum);

         //calling the delegate using the named methods 
         nc(5);

         //instantiating the delegate using another named methods 
         nc =  new NumberChanger(MultNum);

         //calling the delegate using the named methods 
         nc(2);
         Console.ReadKey();
      }
   }
}
```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Anonymous Method: 10
Named Method: 15
Named Method: 30
```