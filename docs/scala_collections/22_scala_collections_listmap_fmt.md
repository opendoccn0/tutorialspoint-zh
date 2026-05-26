# Scala 集合 - ListMap

Scala 映射是键/值对的集合。任何值都可以根据其键来检索。键在 `Map` 中是唯一的，但值不必是唯一的。`ListMap` 实现了不可变映射并使用 list 来实现相同的功能。它与少量元素一起使用。

## 声明 ListMap 变量

以下是声明 `ListMap` 变量的语法。

### 句法

```scala
val colors = ListMap("red" -> "#FF0000", "azure" -> "#F0FFFF", "peru" -> "#CD853F")
```

这里，`colors` 被声明为 `Strings`、`Int` 的哈希映射，它具有三个键值对。可以使用如下命令添加值 -

### 命令

```scala
var myMap1: ListMap[Char, Int] = colors + ("black" -> "#000000");
```

## 处理 ListMap

下面是一个示例程序，展示了如何创建、初始化和处理 `ListMap` -

### 例子

```scala
import scala.collection.immutable.ListMap

object Demo {
   def main(args: Array[String]) = {
      var myMap: ListMap[String,String] = ListMap(
         "red" -> "#FF0000", "azure" -> "#F0FFFF", "peru" -> "#CD853F"
      );
      // Add an element
      var myMap1: ListMap[String,String] = myMap + ("white" -> "#FFFFFF");
      // Print key values
      myMap.keys.foreach{
         i =>
         print( "Key = " + i )
         println(" Value = " + myMap(i) )
      }
      if( myMap.contains( "red" )) {
         println("Red key exists with value :"  + myMap("red"))
      } else {
         println("Red key does not exist")
      }
      if( myMap.contains( "maroon" )) {
         println("Maroon key exists with value :"  + myMap("maroon"))
      } else {
         println("Maroon key does not exist")
      }
      //removing element
      var myMap2: ListMap[String,String] = myMap - ("white");
      // Create empty map
      var myMap3: ListMap[String,String] = ListMap.empty[String, String];
      println(myMap1);
      println(myMap2);
      println(myMap3);
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
Key = red Value = #FF0000
Key = azure Value = #F0FFFF
Key = peru Value = #CD853F
Red key exists with value :#FF0000
Maroon key does not exist
ListMap(red -> #FF0000, azure -> #F0FFFF, peru -> #CD853F, white -> #FFFFFF)
ListMap(red -> #FF0000, azure -> #F0FFFF, peru -> #CD853F)
ListMap()
```