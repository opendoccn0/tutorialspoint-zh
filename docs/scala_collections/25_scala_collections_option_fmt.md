# Scala 集合 - 选项

Scala `Option[T]` 是给定类型的零个或一个元素的容器。`Option[T]` 可以是 `Some[T]` 或 `None` 对象，它表示缺失值。例如，如果找到与给定键对应的值，则 Scala 的 `Map` 的 `get` 方法将生成 `Some(value)`；如果给定键未在 `Map` 中定义，则生成 `None`。

选项类型在 Scala 程序中经常使用，您可以将其与 Java 中表示没有值的空值进行比较。例如，`java.util.HashMap` 的 `get` 方法返回存储在 `HashMap` 中的值，如果未找到值，则返回 `null`。

假设我们有一个根据主键从数据库检索记录的方法。

```scala
def findPerson(key: Int): Option[Person]
```

如果找到记录，该方法将返回 `Some[Person]`；如果未找到记录，则返回 `None`。让我们按照以下程序进行操作。

### 例子

```scala
object Demo {
   def main(args: Array[String]) {
      val capitals = Map("France" -> "Paris", "Japan" -> "Tokyo")
      println("capitals.get( \"France\" ) : " +  capitals.get( "France" ))
      println("capitals.get( \"India\" ) : " +  capitals.get( "India" ))
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
>scalac Demo.scala
>scala Demo
```

### 输出

```
capitals.get( "France" ) : Some(Paris)
capitals.get( "India" ) : None
```

分离可选值的最常见方法是通过模式匹配。例如尝试以下程序。

### 例子

```scala
object Demo {
   def main(args: Array[String]) {
      val capitals = Map("France" -> "Paris", "Japan" -> "Tokyo")
      println("show(capitals.get( \"Japan\")) : " + show(capitals.get( "Japan")) )
      println("show(capitals.get( \"India\")) : " + show(capitals.get( "India")) )
   }
   def show(x: Option[String]) = x match {
      case Some(s) => s
      case None => "?"
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
>scalac Demo.scala
>scala Demo
```

### 输出

```
show(capitals.get( "Japan")) : Tokyo
show(capitals.get( "India")) : ?
```

## 使用 `getOrElse()` 方法

以下示例程序展示了如何使用 `getOrElse()` 方法在不存在值时访问值或默认值。

### 例子

```scala
object Demo {
   def main(args: Array[String]) {
      val a:Option[Int] = Some(5)
      val b:Option[Int] = None 
      println("a.getOrElse(0): " + a.getOrElse(0) )
      println("b.getOrElse(10): " + b.getOrElse(10) )
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
>scalac Demo.scala
>scala Demo
```

### 输出

```
a.getOrElse(0): 5
b.getOrElse(10): 10
```

## 使用 `isEmpty()` 方法

下面的示例程序展示了如何使用 `isEmpty()` 方法来检查选项是否为 `None`。

### 例子

```scala
object Demo {
   def main(args: Array[String]) {
      val a:Option[Int] = Some(5)
      val b:Option[Int] = None 
      println("a.isEmpty: " + a.isEmpty )
      println("b.isEmpty: " + b.isEmpty )
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
>scalac Demo.scala
>scala Demo
```

### 输出

```
a.isEmpty: false
b.isEmpty: true
```