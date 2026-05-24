# Java - 变量类型

* * *

变量为我们提供了程序可以操作的命名存储。Java中的每个变量都有一个特定的类型，它决定了变量内存的大小和布局；该内存中可以存储的值的范围；以及可以应用于变量的操作集。

您必须先声明所有变量，然后才能使用它们。以下是变量声明的基本形式 -

```
data type variable [ = value][, variable [ = value] ...] ;

```

这里的*数据类型*是Java的数据类型之一，*变量*是变量的名称。要声明多个指定类型的变量，可以使用逗号分隔的列表。

以下是 Java 中变量声明和初始化的有效示例 -

## 例子

```
int a, b, c;         // Declares three ints, a, b, and c.
int a = 10, b = 10;  // Example of initialization
byte B = 22;         // initializes a byte type variable B.
double pi = 3.14159; // declares and assigns a value of PI.
char a = 'a';        // the char variable a iis initialized with value 'a'

```

本章将解释 Java 语言中可用的各种变量类型。Java 中有三种变量 -

*   局部变量
*   实例变量
*   类/静态变量

## 局部变量

*   局部变量在方法、构造函数或块中声明。

*   局部变量在进入方法、构造函数或块时创建，一旦退出方法、构造函数或块，变量将被销毁。

*   访问修饰符不能用于局部变量。

*   局部变量仅在声明的方法、构造函数或块中可见。

*   局部变量在内部堆栈级别实现。

*   局部变量没有默认值，因此应在首次使用前声明局部变量并为其赋予初始值。

### 例子

这里，*年龄*是一个局部变量。这是在*pupAge()*方法内部定义的，其范围仅限于该方法。

```
public class Test {
   public void pupAge() {
      int age = 0;
      age = age + 7;
      System.out.println("Puppy age is : " + age);
   }

   public static void main(String args[]) {
      Test test = new Test();
      test.pupAge();
   }
}

```

### 输出

```
Puppy age is: 7

```

### 例子

下面的例子使用了*age*，但没有初始化它，所以在编译时会报错。

```
public class Test {
   public void pupAge() {
      int age;
      age = age + 7;
      System.out.println("Puppy age is : " + age);
   }

   public static void main(String args[]) {
      Test test = new Test();
      test.pupAge();
   }
}

```

### 输出

```
Test.java:4:variable number might not have been initialized
age = age + 7;
         ^
1 error

```

## 实例变量

*   实例变量在类中声明，但在方法、构造函数或任何块之外。

*   当在堆中为对象分配空间时，将为每个实例变量值创建一个槽。

*   实例变量在使用关键字“new”创建对象时创建，并在对象销毁时销毁。

*   实例变量保存的值必须由多个方法、构造函数或块引用，或者必须存在于整个类中的对象状态的基本部分。

*   实例变量可以在使用之前或之后在类级别声明。

*   可以为实例变量指定访问修饰符。

*   实例变量对于类中的所有方法、构造函数和块都是可见的。通常，建议将这些变量设为私有（访问级别）。但是，可以使用访问修饰符为这些变量提供子类的可见性。

*   实例变量有默认值。对于数字，默认值为 0，对于布尔值，默认值为 false，对于对象引用，默认值为 null。可以在声明期间或构造函数内赋值。

*   实例变量可以通过调用类内部的变量名直接访问。但是，在静态方法中（当实例变量被赋予可访问性时），应使用完全限定名称来调用它们。*对象引用.变量名称*。

### 例子

```
import java.io.*;

public class Employee {

   // this instance variable is visible for any child class.
   public String name;

   // salary  variable is visible in Employee class only.
   private double salary;

   // The name variable is assigned in the constructor.
   public Employee (String empName) {
      name = empName;
   }

   // The salary variable is assigned a value.
   public void setSalary(double empSal) {
      salary = empSal;
   }

   // This method prints the employee details.
   public void printEmp() {
      System.out.println("name  : " + name );
      System.out.println("salary :" + salary);
   }

   public static void main(String args[]) {
      Employee empOne = new Employee("Ransika");
      empOne.setSalary(1000);
      empOne.printEmp();
   }
}

```

### 输出

```
name  : Ransika
salary :1000.0

```

## 类/静态变量

*   类变量也称为静态变量，在类中使用 static 关键字声明，但在方法、构造函数或块之外。

*   每个类的每个类变量只有一个副本，无论从它创建了多少个对象。

*   除了声明为常量之外，静态变量很少使用。常量是声明为公共/私有、最终和静态的变量。常量变量永远不会改变其初始值。

*   静态变量存储在静态内存中。除了声明为final 并用作公共或私有常量之外，很少使用静态变量。

*   静态变量在程序启动时创建，在程序停止时销毁。

*   可见性与实例变量类似。然而，大多数静态变量都被声明为公共的，因为它们必须可供类的用户使用。

*   默认值与实例变量相同。对于数字，默认值为 0；对于布尔值来说，它是 false；对于对象引用，它为空。可以在声明期间或构造函数内赋值。此外，可以在特殊的静态初始化块中分配值。

*   可以通过使用类名*ClassName.VariableName*调用来访问静态变量。

*   当将类变量声明为 public static final 时，变量名（常量）全部为大写。如果静态变量不是public和final，则命名语法与实例变量和局部变量相同。

### 例子

```
import java.io.*;

public class Employee {

   // salary  variable is a private static variable
   private static double salary;

   // DEPARTMENT is a constant
   public static final String DEPARTMENT = "Development ";

   public static void main(String args[]) {
      salary = 1000;
      System.out.println(DEPARTMENT + "average salary:" + salary);
   }
}

```

### 输出

```
Development average salary:1000

```

**注意**- 如果从外部类访问变量，则应将常量作为 Employee.DEPARTMENT 访问

## 下一步是什么？

您已经在本章中使用了访问修饰符（公共和私有）。下一章将详细解释访问修饰符和非访问修饰符。