# C# - 结构

* * *

在 C# 中，结构体是一种值类型数据类型。它可以帮助您使单个变量保存各种数据类型的相关数据。struct关键字用于创建结构**。**

结构用于表示记录。假设您想跟踪图书馆中的书籍。您可能想要跟踪每本书的以下属性 -

*   标题
*   作者
*   主题
*   图书编号

## 定义结构

要定义结构，必须使用 struct 语句。struct 语句定义了一种新的数据类型，为您的程序提供了多个成员。

例如，以下是声明 Book 结构的方法 -

```
struct Books {
   public string title;
   public string author;
   public string subject;
   public int book_id;
};  

```

以下程序显示了该结构的使用 -

[*现场演示*](http://tpcg.io/PCFGlU) *```
using System;

struct Books {
   public string title;
   public string author;
   public string subject;
   public int book_id;
};  

public class testStructure {
   public static void Main(string[] args) {
      Books Book1;   /* Declare Book1 of type Book */
      Books Book2;   /* Declare Book2 of type Book */

      /* book 1 specification */
      Book1.title = "C Programming";
      Book1.author = "Nuha Ali"; 
      Book1.subject = "C Programming Tutorial";
      Book1.book_id = 6495407;

      /* book 2 specification */
      Book2.title = "Telecom Billing";
      Book2.author = "Zara Ali";
      Book2.subject =  "Telecom Billing Tutorial";
      Book2.book_id = 6495700;

      /* print Book1 info */
      Console.WriteLine( "Book 1 title : {0}", Book1.title);
      Console.WriteLine("Book 1 author : {0}", Book1.author);
      Console.WriteLine("Book 1 subject : {0}", Book1.subject);
      Console.WriteLine("Book 1 book_id :{0}", Book1.book_id);

      /* print Book2 info */
      Console.WriteLine("Book 2 title : {0}", Book2.title);
      Console.WriteLine("Book 2 author : {0}", Book2.author);
      Console.WriteLine("Book 2 subject : {0}", Book2.subject);
      Console.WriteLine("Book 2 book_id : {0}", Book2.book_id);       

      Console.ReadKey();
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Book 1 title : C Programming
Book 1 author : Nuha Ali
Book 1 subject : C Programming Tutorial
Book 1 book_id : 6495407
Book 2 title : Telecom Billing
Book 2 author : Zara Ali
Book 2 subject : Telecom Billing Tutorial
Book 2 book_id : 6495700

```

## C# 结构体的特点

您已经使用了一个名为 Books 的简单结构。C# 中的结构与传统 C 或 C++ 中的结构有很大不同。C# 结构具有以下特征 -

*   结构可以具有方法、字段、索引器、属性、运算符方法和事件。

*   结构可以定义构造函数，但不能定义析构函数。但是，您无法为结构定义默认构造函数。默认构造函数是自动定义的，无法更改。

*   与类不同，结构不能继承其他结构或类。

*   结构不能用作其他结构或类的基础。

*   一个结构可以实现一个或多个接口。

*   结构成员不能指定为抽象、虚拟或受保护的。

*   **当您使用New**运算符创建结构对象时，它会被创建并调用适当的构造函数。与类不同，结构体可以在不使用 New 运算符的情况下进行实例化。

*   如果不使用 New 运算符，则字段将保持未分配状态，并且在所有字段都初始化之前无法使用该对象。

## 类与结构

类和结构有以下基本区别 -

*   类是引用类型，结构是值类型
*   结构体不支持继承
*   结构体不能有默认构造函数

根据上述讨论，让我们重写前面的例子 -

[*现场演示*](http://tpcg.io/VJUEs4) *```
using System;

struct Books {
   private string title;
   private string author;
   private string subject;
   private int book_id;

   public void getValues(string t, string a, string s, int id) {
      title = t;
      author = a;
      subject = s;
      book_id = id;
   }

   public void display() {
      Console.WriteLine("Title : {0}", title);
      Console.WriteLine("Author : {0}", author);
      Console.WriteLine("Subject : {0}", subject);
      Console.WriteLine("Book_id :{0}", book_id);
   }
};  

public class testStructure {

   public static void Main(string[] args) {
      Books Book1 = new Books();   /* Declare Book1 of type Book */
      Books Book2 = new Books();   /* Declare Book2 of type Book */

      /* book 1 specification */
      Book1.getValues("C Programming",
      "Nuha Ali", "C Programming Tutorial",6495407);

      /* book 2 specification */
      Book2.getValues("Telecom Billing",
      "Zara Ali", "Telecom Billing Tutorial", 6495700);

      /* print Book1 info */
      Book1.display();

      /* print Book2 info */
      Book2.display(); 

      Console.ReadKey();
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Title : C Programming
Author : Nuha Ali
Subject : C Programming Tutorial
Book_id : 6495407
Title : Telecom Billing
Author : Zara Ali
Subject : Telecom Billing Tutorial
Book_id : 6495700

```**