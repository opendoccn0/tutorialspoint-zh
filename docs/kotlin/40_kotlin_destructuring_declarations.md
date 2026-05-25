# Kotlin - 解构声明

* * *

Kotlin 包含其他编程语言的许多功能。它允许您一次声明多个变量。这种技术称为解构声明。

以下是解构声明的基本语法。

```
val (name, age) = person

```

在上面的语法中，我们创建了一个对象并在一条语句中将所有它们一起定义。稍后我们可以按如下方式使用它们。

```
println(name)
println(age)

```

现在，让我们看看如何在实际应用程序中使用它。考虑以下示例，其中我们创建一个具有某些属性的 Student 类，稍后我们将使用它们来打印对象值。

[*现场演示*](http://tpcg.io/T8eRWW) *```
fun main(args: Array<String>) {
   val s = Student("TutorialsPoint.com","Kotlin")
   val (name,subject) = s
   println("You are learning "+subject+" from "+name)
}
data class Student( val a :String,val b: String ){
   var name:String = a
   var subject:String = b
}

```

上面的代码将在浏览器中产生以下输出。

```
You are learning Kotlin from TutorialsPoint.com

```*