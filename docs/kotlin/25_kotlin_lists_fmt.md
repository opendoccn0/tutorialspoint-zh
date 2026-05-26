# Kotlin - 列表

Kotlin 列表是一个有序的项目集合。Kotlin 列表可以是可变的 (`mutableListOf`) 或只读的 (`listOf`)。可以使用索引来访问列表的元素。Kotlin 可变或不可变列表可以有重复的元素。

## 创建 Kotlin 列表

对于列表创建，请使用标准库函数 `listOf()` 来创建只读列表，使用 `mutableListOf()` 来创建可变列表。

> 为了防止不必要的修改，请通过将可变列表强制转换为 `List` 来获取可变列表的只读视图。

### 例子

```kotlin
fun main() {
    val theList = listOf("one", "two", "three", "four")
    println(theList)

    val theMutableList = mutableListOf("one", "two", "three", "four")
    println(theMutableList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[one, two, three, four]
[one, two, three, four]
```

## 循环 Kotlin 列表

有多种方法可以循环遍历 Kotlin 列表。让我们一一研究一下：

### 使用 `toString()` 函数

```kotlin
fun main() {
    val theList = listOf("one", "two", "three", "four")
    println(theList.toString())
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[one, two, three, four]
```

### 使用迭代器

```kotlin
fun main() {
    val theList = listOf("one", "two", "three", "four")

    val itr = theList.listIterator() 
    while (itr.hasNext()) {
        println(itr.next())
    }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
one
two
three
four
```

### 使用 `for` 循环

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   for (i in theList.indices) {
      println(theList[i])
   }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
one
two
three
four
```

### 使用 `forEach`

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   theList.forEach { println(it) }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
one
two
three
four
```

> 注意 - 这里 `it` 的工作方式类似于 Java 中的 `this` 运算符。

## Kotlin 列表的大小

我们可以使用 `size` 属性来获取列表中元素的总数：

```kotlin
fun main() {
    val theList = listOf("one", "two", null, "four", "five")

    println("Size of the list " + theList.size)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Size of the list 5
```

## “in” 运算符

`in` 运算符可用于检查列表中元素是否存在。

### 例子

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   if("two" in theList){
      println(true)
   }else{
      println(false)
   }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
true
```

## `contains()` 方法

`contains()` 方法还可用于检查列表中元素是否存在。

### 例子

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   if(theList.contains("two")){
      println(true)
   }else{
      println(false)
   }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
true
```

## `isEmpty()` 方法

如果集合为空（不包含任何元素），`isEmpty()` 方法返回 `true`，否则返回 `false`。

### 例子

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   if(theList.isEmpty()){
      println(true)
   }else{
      println(false)
   }
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
false
```

## `indexOf()` 方法

`indexOf()` 方法返回指定元素在列表中第一次出现的索引，如果指定元素不包含在列表中，则返回 -1。

### 例子

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   println("Index of 'two' :  " + theList.indexOf("two"))
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Index of 'two' :  1
```

## `get()` 方法

`get()` 方法可用于获取列表中指定索引处的元素。第一个元素索引将为零。

### 例子

```kotlin
fun main() {
   val theList = listOf("one", "two", "three", "four")

   println("Element at 3rd position " + theList.get(2))
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
Element at 3rd position three
```

## 列表添加

我们可以使用 `+` 运算符将两个或多个列表添加到单个列表中。这会将第二个列表添加到第一个列表中，甚至重复的元素也会被添加。

### 例子

```kotlin
fun main() {
    val firstList = listOf("one", "two", "three")
    val secondList = listOf("four", "five", "six")
    val resultList = firstList + secondList

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[one, two, three, four, five, six]
```

## 列表减法

我们可以使用 `-` 运算符从另一个列表中减去一个列表。此操作将从第一个列表中删除公共元素并返回结果。

### 例子

```kotlin
fun main() {
    val firstList = listOf("one", "two", "three")
    val secondList = listOf("one", "five", "six")
    val resultList = firstList - secondList

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[two, three]
```

## 切片列表

我们可以使用 `slice()` 方法从给定列表中获取子列表，该方法利用元素索引的范围。

### 例子

```kotlin
fun main() {
    val theList = listOf("one", "two", "three", "four", "five")
    val resultList = theList.slice( 2..4)

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[three, four, five]
```

## 删除空列表

我们可以使用 `filterNotNull()` 方法从 Kotlin 列表中删除 `null` 元素。

```kotlin
fun main() {
    val theList = listOf("one", "two", null, "four", "five")
    val resultList = theList.filterNotNull()

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[one, two, four, five]
```

## 过滤元件

我们可以使用 `filter()` 方法来过滤掉与给定谓词匹配的元素。

```kotlin
fun main() {
    val theList = listOf(10, 20, 30, 31, 40, 50, -1, 0)
    val resultList = theList.filter{ it > 30}

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[31, 40, 50]
```

## 删除前 N 个元素

我们可以使用 `drop()` 方法从列表中删除前 N 个元素。

```kotlin
fun main() {
    val theList = listOf(10, 20, 30, 31, 40, 50, -1, 0)
    val resultList = theList.drop(3)

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[31, 40, 50, -1, 0]
```

## 对列表元素进行分组

我们可以使用 `groupBy()` 方法对与给定谓词匹配的元素进行分组。

```kotlin
fun main() {
    val theList = listOf(10, 12, 30, 31, 40, 9, -3, 0)
    val resultList = theList.groupBy{ it % 3}

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
{1=[10, 31, 40], 0=[12, 30, 9, -3, 0]}
```

## 映射列表元素

我们可以使用 `map()` 方法使用提供的函数来映射所有元素：。

```kotlin
fun main() {
    val theList = listOf(10, 12, 30, 31, 40, 9, -3, 0)
    val resultList = theList.map{ it / 3 }

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[3, 4, 10, 10, 13, 3, -1, 0]
```

## 分块列表元素

我们可以使用 `chunked()` 方法从列表中创建给定大小的块。最后一个块的元素可能不等于基于列表中元素总数的块大小的数量。

```kotlin
fun main() {
    val theList = listOf(10, 12, 30, 31, 40, 9, -3, 0)
    val resultList = theList.chunked(3)

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[[10, 12, 30], [31, 40, 9], [-3, 0]]
```

## 窗口化列表元素

我们可以通过在元素集合上移动给定大小的滑动窗口来对元素范围列表使用 `windowed()` 方法。

```kotlin
fun main() {
    val theList = listOf(10, 12, 30, 31, 40, 9, -3, 0)
    val resultList = theList.windowed(3)

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[[10, 12, 30], [12, 30, 31], [30, 31, 40], [31, 40, 9], [40, 9, -3], [9, -3, 0]]
```

默认情况下，滑动窗口每次都会向前移动一步，但我们可以通过传递自定义步长值来更改它：

```kotlin
fun main() {
    val theList = listOf(10, 12, 30, 31, 40, 9, -3, 0)
    val resultList = theList.windowed(3, 3)

    println(resultList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[[10, 12, 30], [31, 40, 9]]
```

## Kotlin 可变列表

我们可以使用 `mutableListOf()` 创建可变列表，稍后我们可以使用 `add()` 在同一个列表中添加更多元素，并且我们可以使用 `remove()` 方法从列表中删除元素。

```kotlin
fun main() {
    val theList = mutableSetOf(10, 20, 30)

    theList.add(40)
    theList.add(50)
    println(theList)

    theList.remove(10)
    theList.remove(30)
    println(theList)
}
```

当你运行上面的 Kotlin 程序时，它将生成以下输出：

```
[10, 20, 30, 40, 50]
[20, 40, 50]
```

## 测验时间（面试和考试准备）

**问题 1 - 我们可以将可变的 Kotlin 列表设为不可变吗？**

[A - 是](javascript:void(0);)

[B-否](javascript:void(0);)

### 答案：A

### 解释

是的，我们可以通过将可变列表转换为不可变列表来将它们转换为 `List`。

**问题 2 - 我们可以添加两个或多个列表并使用 `+` 运算符创建单个列表：**

[A - 正确](javascript:void(0);)

[B - 错误](javascript:void(0);)

### 答案：A

### 解释

是的，我们可以添加或减去两个 Kotlin 列表并生成第三个列表。

**问题 2 - Kotlin list `get()` 方法有什么作用？**

[A - 它从给定索引获取列表元素。](javascript:void(0);)

[B - 返回列表中的所有值](javascript:void(0);)

[C - 列表不支持这种方法](javascript:void(0);)

[D - 以上都不是](javascript:void(0);)

### 答案：A

### 解释

`get()` 方法用于从给定索引获取列表元素。