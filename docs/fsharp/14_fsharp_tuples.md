# F# - 元组

* * *

元**组**是用逗号分隔的值的集合。它们用于创建临时数据结构，将相关值组合在一起。

例如，(“Zara Ali”，“Hyderabad”，10) 是一个具有两个字符串值和一个 int 值的三元组，它的类型为 (string * string * int)。

元组可以是相同或不同类型的对、三元组等。

这里提供了一些例子 -

```
// Tuple of two integers.
( 4, 5 )

// Triple of strings.
( "one", "two", "three" )

// Tuple of unknown types.
( a, b )

// Tuple that has mixed types.
( "Absolute Classes", 1, 2.0 )

// Tuple of integer expressions.
( a * 4, b + 7)

```

## 例子

该程序有一个函数，它接受四个浮点值的元组并返回平均值 -

[*现场演示*](http://tpcg.io/AWh7ES) *```
let averageFour (a, b, c, d) =
   let sum = a + b + c + d
   sum / 4.0

let avg:float = averageFour (4.0, 5.1, 8.0, 12.0)
printfn "Avg of four numbers: %f" avg

```

当您编译并执行该程序时，它会产生以下输出 -

```
Avg of four numbers: 7.275000

```

## 访问各个元组成员

可以使用模式匹配来评估和打印元组的各个成员。

下面的例子说明了这个概念 -

### 例子

[*现场演示*](http://tpcg.io/H9fuhG) *```
let display tuple1 =
   match tuple1 with
   | (a, b, c) -> printfn "Detail Info: %A %A %A" a b c

display ("Zara Ali", "Hyderabad", 10 )

```

当您编译并执行该程序时，它会产生以下输出 -

```
Detail Info: "Zara Ali" "Hyderabad" 10

```

F# 有两个内置函数**fst**和**snd，**它们返回二元组中的第一项和第二项。

下面的例子说明了这个概念 -

### 例子

[*现场演示*](http://tpcg.io/Dye5gg) *```
printfn "First member: %A" (fst(23, 30))
printfn "Second member: %A" (snd(23, 30))

printfn "First member: %A" (fst("Hello", "World!"))
printfn "Second member: %A" (snd("Hello", "World!"))

let nameTuple = ("Zara", "Ali")

printfn "First Name: %A" (fst nameTuple)
printfn "Second Name: %A" (snd nameTuple)

```

当您编译并执行该程序时，它会产生以下输出 -

```
First member: 23
Second member: 30
First member: "Hello"
Second member: "World!"
First Name: "Zara"
Second Name: "Ali"

```***