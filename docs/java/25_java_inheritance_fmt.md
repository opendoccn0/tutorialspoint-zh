# Java-继承

继承可以定义为一个类获取另一个类的属性（方法和字段）的过程。通过使用继承，信息可以按层次结构顺序进行管理。

继承其他类的属性的类称为子类（派生类、子类），继承其他类的属性的类称为超类（基类、父类）。

## 扩展关键字

`extends`是用于继承类的属性的关键字。以下是 `extends` 关键字的语法。

### 句法

```
class Super {
   .....
   .....
}
class Sub extends Super {
   .....
   .....
}
```

## 示例代码

以下是演示 Java 继承的示例。在此示例中，您可以观察两个类，即 `Calculation` 和 `My_Calculation`。

使用`extends`关键字，`My_Calculation`继承了`Calculation`类的`addition()`和`Subtraction()`方法。

将以下程序复制并粘贴到名为 `My_Calculation.java` 的文件中

### 例子

```
class Calculation {
   int z;

   public void addition(int x, int y) {
      z = x + y;
      System.out.println("The sum of the given numbers:"+z);
   }

   public void Subtraction(int x, int y) {
      z = x - y;
      System.out.println("The difference between the given numbers:"+z);
   }
}

public class My_Calculation extends Calculation {
   public void multiplication(int x, int y) {
      z = x * y;
      System.out.println("The product of the given numbers:"+z);
   }

   public static void main(String args[]) {
      int a = 20, b = 10;
      My_Calculation demo = new My_Calculation();
      demo.addition(a, b);
      demo.Subtraction(a, b);
      demo.multiplication(a, b);
   }
}
```

编译并执行上述代码，如下所示。

```
javac My_Calculation.java
java My_Calculation
```

执行程序后，将产生以下结果 -

### 输出

```
The sum of the given numbers:30
The difference between the given numbers:10
The product of the given numbers:200
```

在给定的程序中，当创建`My_Calculation`类的对象时，会在其中创建超类内容的副本。这就是为什么，使用子类的对象可以访问超类的成员。

![遗产](img/ac85c50710df096e701dc260ddb82733.png)

超类引用变量可以保存子类对象，但使用该变量只能访问超类的成员，因此要访问两个类的成员，建议始终创建子类的引用变量。

如果您考虑上面的程序，您可以实例化该类，如下所示。但是使用超类引用变量（本例中为`cal`），您无法调用属于子类 `My_Calculation` 的方法`multiplication()`。

```
Calculation demo = new My_Calculation();
demo.addition(a, b);
demo.Subtraction(a, b);
```

**注意**- 子类继承其超类的所有成员（字段、方法和嵌套类）。构造函数不是成员，因此不能被子类继承，但可以从子类调用超类的构造函数。

## 超级关键字

`super`关键字与`this`关键字类似。以下是使用 `super` 关键字的场景。

*   它用于**区分**超类成员和子类成员（如果它们具有相同的名称）。
*   它用于从子类**调用超类构造函数。**

### 区分会员

如果一个类继承了另一个类的属性。如果超类的成员与子类的名称相同，为了区分这些变量，我们使用 `super` 关键字，如下所示。

```
super.variable
super.method();
```

### 示例代码

本节为您提供了一个演示`super`关键字用法的程序。

在给定的程序中，您有两个类，即`Sub_class`和`Super_class`，它们都有一个名为 `display()` 且具有不同实现的方法，以及一个名为 `num` 且具有不同值的变量。我们调用两个类的 `display()` 方法并打印两个类的变量 `num` 的值。在这里您可以看到我们使用了 `super` 关键字来区分超类和子类的成员。

将该程序复制并粘贴到名为 `Sub_class.java` 的文件中。

**例子**

```
class Super_class {
   int num = 20;

   // display method of superclass
   public void display() {
      System.out.println("This is the display method of superclass");
   }
}

public class Sub_class extends Super_class {
   int num = 10;

   // display method of sub class
   public void display() {
      System.out.println("This is the display method of subclass");
   }

   public void my_method() {
      // Instantiating subclass
      Sub_class sub = new Sub_class();

      // Invoking the display() method of sub class
      sub.display();

      // Invoking the display() method of the superclass
      super.display();

      // printing the value of variable named num of subclass
      System.out.println("value of the variable named num in sub class:"+ sub.num);

      // printing the value of variable num of superclass
      System.out.println("value of the variable named num in super class:"+ super.num);
   }

   public static void main(String args[]) {
      Sub_class obj = new Sub_class();
      obj.my_method();
   }
}
```

使用以下语法编译并执行上述代码。

```
javac Super_Demo
java Super
```

执行程序时，您将得到以下结果 -

**输出**

```
This is the display method of subclass
This is the display method of superclass
value of the variable named num in sub class:10
value of the variable named num in super class:20
```

## 调用超类构造函数

如果一个类继承了另一个类的属性，则子类会自动获取超类的默认构造函数。但如果要调用超类的参数化构造函数，则需要使用 `super` 关键字，如下所示。

```
super(values);
```

### 示例代码

本节给出的程序演示了如何使用 `super` 关键字来调用超类的参数化构造函数。该程序包含一个超类和一个子类，其中超类包含一个接受整数值的参数化构造函数，我们使用 `super` 关键字来调用超类的参数化构造函数。

将以下程序复制并粘贴到名为 `Subclass.java` 的文件中

**例子**

```
class Superclass {
   int age;

   Superclass(int age) {
      this.age = age; 		 
   }

   public void getAge() {
      System.out.println("The value of the variable named age in super class is: " +age);
   }
}

public class Subclass extends Superclass {
   Subclass(int age) {
      super(age);
   }

   public static void main(String args[]) {
      Subclass s = new Subclass(24);
      s.getAge();
   }
}
```

使用以下语法编译并执行上述代码。

```
javac Subclass
java Subclass
```

**输出**

```
The value of the variable named age in super class is: 24
```

## IS-A关系

IS-A 是一种说法：这个对象是那个对象的一种类型。让我们看看如何使用`extends`关键字来实现继承。

```
public class Animal {
}

public class Mammal extends Animal {
}

public class Reptile extends Animal {
}

public class Dog extends Mammal {
}
```

现在，基于上面的例子，在面向对象的术语中，以下是正确的 -

*   动物是哺乳动物类的超类。
*   `Animal` 是 `Reptile` 类的超类。
*   哺乳动物和爬行动物是动物类的子类。
*   狗是哺乳动物和动物类的子类。

现在，如果我们考虑 IS-A 关系，我们可以说 -

*   哺乳动物是动物
*   爬行动物是一种动物
*   狗是哺乳动物
*   因此：狗也是一种动物

通过使用`extends`关键字，子类将能够继承超类的所有属性，除了超类的私有属性之外。

通过使用实例运算符，我们可以确保 `Mammal` 实际上是 `Animal`。

### 例子

```
class Animal {
}

class Mammal extends Animal {
}

class Reptile extends Animal {
}

public class Dog extends Mammal {

   public static void main(String args[]) {
      Animal a = new Animal();
      Mammal m = new Mammal();
      Dog d = new Dog();

      System.out.println(m instanceof Animal);
      System.out.println(d instanceof Mammal);
      System.out.println(d instanceof Animal);
   }
}
```

### 输出

```
true
true
true
```

既然我们对`extends`关键字有了很好的了解，那么让我们看看如何使用`implements`关键字来获取IS-A关系。

通常，`implements`关键字与类一起使用来继承接口的属性。接口永远不能由类扩展。

**例子**

```
public interface Animal {
}

public class Mammal implements Animal {
}

public class Dog extends Mammal {
}
```

## 关键字的实例

让我们使用`instanceof`运算符来检查确定`Mammal`是否实际上是一个`Animal`，而`dog`是否实际上是一个`Animal`。

### 例子

```
interface Animal{}
class Mammal implements Animal{}

public class Dog extends Mammal {

   public static void main(String args[]) {
      Mammal m = new Mammal();
      Dog d = new Dog();

      System.out.println(m instanceof Animal);
      System.out.println(d instanceof Mammal);
      System.out.println(d instanceof Animal);
   }
}
```

### 输出

```
true
true
true
```

## HAS-A 关系

这些关系主要基于用途。这决定了某个类是否**拥有某个**东西。这种关系有助于减少代码重复和错误。

让我们看一个例子 -

### 例子

```
public class Vehicle{}
public class Speed{}

public class Van extends Vehicle {
   private Speed sp;
} 
```

这表明该厢式货车具有 A 级速度。通过为 `Speed` 建立一个单独的类，我们不必将属于 speed 的整个代码放入 `Van` 类中，这使得可以在多个应用程序中重用 `Speed` 类。

在面向对象的特性中，用户不需要关心哪个对象正在做真正的工作。为了实现这一点，`Van` 类向 `Van` 类的用户隐藏了实现细节。因此，基本上发生的情况是用户会要求 `Van` 类执行某个操作，而 `Van` 类将自行完成该工作或要求另一个类执行该操作。

## 继承的类型

继承有多种类型，如下所示。

![继承的类型](img/5d3a1c8789be0d642879037d52ca5da9.png)

要记住的一个非常重要的事实是 Java 不支持多重继承。这意味着一个类不能扩展多个类。因此以下是非法的 -

### 例子

```
public class extends Animal, Mammal{} 
```

然而，一个类可以实现一个或多个接口，这帮助Java摆脱了多重继承的不可能性。