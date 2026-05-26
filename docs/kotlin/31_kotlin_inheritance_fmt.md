# Kotlin - 继承

## 继承概述

继承可以定义为一个类获取另一个类的成员（方法和属性）的过程。通过使用继承，信息可以按层次结构顺序进行管理。

继承其他类成员的类称为**子类**（派生类或子类），而其成员被继承的类称为**超类**（基类或父类）。

继承是面向对象编程的关键特征之一，它允许用户从现有类创建新类。通过继承，我们可以继承基类的所有功能，并且还可以拥有自己的附加功能。

Kotlin 中的所有类都有一个名为 `Any` 的公共超类，它是未声明超类型的类的默认超类：

```kotlin
class Example // Implicitly inherits from Any
```

Kotlin 超类 `Any` 具有三个方法：`equals()`、`hashCode()` 和 `toString()`。因此，这些方法是为所有 Kotlin 类定义的。

Kotlin 中的所有内容默认都是 `final` 的，因此，我们需要在类声明前面使用关键字 `open`，使其可被其他类继承。Kotlin 使用运算符 `:` 来继承类。

### 例子

看一下下面的继承示例。

```kotlin
open class ABC {
   fun think() {
      println("Hey!! i am thiking ")
   }
}
class BCD: ABC() { // inheritence happend using default constructor
}

fun main(args: Array<String>) {
   var a = BCD()
   a.think()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Hey!! i am thiking
```

## 重写方法

现在，如果我们想在子类中**重写** `think()` 方法该怎么办？然后，我们需要考虑以下示例，其中我们创建两个类并将其函数之一重写到子类中。

```kotlin
open class ABC {
   open fun think() {
      println("Hey!! i am thinking ")
   }
}
class BCD: ABC() { // inheritance happens using default constructor
   override fun think() {
      println("I am from Child")
   }
}
fun main(args: Array<String>) {
   var a = BCD()
   a.think()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
I am from Child
```

用关键字 `override` 标记的成员本身是 `open` 的，因此它可能会在子类中被覆盖。如果您想禁止重新覆盖它，那么您必须按如下方式将其定为 `final` 版本：

```kotlin
class BCD: ABC() {
   final override fun think() {
      println("I am from Child")
   }
}
```

## 重写属性

重写机制对属性的作用与对方法的作用相同。在超类上声明然后在派生类上重新声明的属性必须以关键字 `override` 开头，并且它们必须具有兼容的类型。

```kotlin
open class ABC {
   open val count: Int = 0

   open fun think() {
      println("Hey!! i am thinking ")
   }
}
class BCD: ABC() {
   override val count: Int

   init {
      count = 100
   }

   override fun think() {
      println("I am from Child")
   }

   fun displayCount() {
      println("Count value is $count")
   }
}
fun main(args: Array<String>) {
   var a = BCD()
   a.displayCount()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Count value is 100
```

> 您还可以使用 `var` 属性覆盖 `val` 属性，但反之则不然。这是允许的，因为 `val` 属性本质上声明了一个 `get` 方法，并且将其重写为 `var` 会在派生类中另外声明一个 `set` 方法。

我们还可以使用 `override` 关键字作为主构造函数中属性声明的一部分。以下示例使用主构造函数来覆盖 `count` 属性，如果我们不向构造函数传递任何值，则默认值为 400：

```kotlin
open class ABC {
   open val count: Int = 0

   open fun think() {
      println("Hey!! i am thinking ")
   }
}
class BCD(override val count: Int = 400): ABC() {

   override fun think() {
      println("I am from Child")
   }

   fun displayCount() {
      println("Count value is $count")
   }
}
fun main(args: Array<String>) {
   var a = BCD(200)
   var b = BCD()
   a.displayCount()
   b.displayCount()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Count value is 200
Count value is 400
```

## 派生类初始化顺序

当我们创建派生类的对象时，构造函数初始化从基类开始。这意味着首先将初始化所有基类属性，然后将调用任何派生类构造函数，并且这同样适用于任何进一步的派生类。

这意味着当执行基类构造函数时，派生类中声明或重写的属性尚未初始化。

```kotlin
open class Base {
   init {
      println("I am in Base class")
   }
}
open class Child: Base() {
   init {
      println("I am in Child class")
   }
}
class GrandChild: Child() {
   init {
      println("I am in Grand Child class")
   }
}
fun main(args: Array<String>) {
   var a = GrandChild()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
I am in Base class
I am in Child class
I am in Grand Child class
```

## 访问超类成员

派生类中的代码可以使用 `super` 关键字直接调用其超类函数和属性：

```kotlin
open class Base() {
   open val name: String
   init {
      name = "Base"
   }
   open fun displayName() {
      println("I am in " + this.name)
   }
}
class Child(): Base() {
   override fun displayName() {
      super.displayName()
      println("I am in " + super.name)
   }
}
fun main(args: Array<String>) {
   var a = Child()
   a.displayName()
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
I am in Base
I am in Base
```

## 多重继承与冲突解决

如果子类从其直接超类继承同一成员的多个实现，则它必须重写该成员并提供自己的实现。

这与从单个父类继承成员的子类不同，在这种情况下，子类不强制提供所有开放成员的实现。

```kotlin
open class Rectangle {
    open fun draw() { /* ... */ }
}

interface Polygon {
    fun draw() { /* ... */ } // interface members are 'open' by default
}

class Square() : Rectangle(), Polygon {
    // The compiler requires draw() to be overridden:
    override fun draw() {
        super<Rectangle>.draw() // call to Rectangle.draw()
        super<Polygon>.draw() // call to Polygon.draw()
    }
}
```

可以同时继承 `Rectangle` 和 `Polygon`，但是它们都有各自的 `draw()` 方法的实现，因此您需要重写 `Square` 中的 `draw()` 并为其提供单独的实现以消除歧义。

## 测验时间（面试和考试准备）

### 问题 1 - 使用哪个关键字使类可继承？

- [A - abstract](javascript:void(0);)
- [B - override](javascript:void(0);)
- [C - open](javascript:void(0);)
- [D - 以上都不是](javascript:void(0);)

#### 答案：C

#### 解释
Kotlin 使用关键字 `open` 使任何类或其成员可继承。

### 问题 2 - 从 Kotlin 继承的角度来看，哪种说法是正确的？

- [A - Kotlin 允许在子类中继承多个类](javascript:void(0);)
- [B - Kotlin 允许重写父类属性和方法](javascript:void(0);)
- [C - Kotlin 按从基类到子类再到孙类的顺序初始化类的属性。](javascript:void(0);)
- [D - 以上所有](javascript:void(0);)

#### 答案：D

#### 解释
从 Kotlin 继承的角度来看，所有给出的陈述都是正确的。

### 问题 3 - 我们如何在子类中访问 Kotlin 父类成员？

- [A - 如果它在父类中打开，则子类可以覆盖它并访问它。](javascript:void(0);)
- [B - 如果它没有打开，那么子类可以使用 `super` 访问它。](javascript:void(0);)
- [C - A 和 B 的陈述是正确的](javascript:void(0);)
- [D - 我们可以在子类中不受任何限制地访问 Kotlin 父类成员。](javascript:void(0);)

#### 答案：C

#### 解释
给定关于访问子类中的父类成员的陈述 A 和 B 是正确的。