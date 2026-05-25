# 斯威夫特 - 角色

* * *

Swift 中的字符是单字符字符串文字，由数据类型**Character****寻址**。看一下下面的例子。它使用两个字符常量 -

[*现场演示*](http://tpcg.io/7VJ1Gm) *```
let char1: Character = "A"
let char2: Character = "B"

print("Value of char1 \(char1)")
print("Value of char2 \(char2)")

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of char1 A
Value of char2 B

```

如果您尝试在字符类型变量或常量中存储多个字符，那么 Swift 4 将不允许这样做。尝试在 Swift 4 Playground 中输入以下示例，甚至在编译之前您都会收到错误消息。

```
// Following is wrong in Swift 4
let char: Character = "AB"

print("Value of char \(char)")

```

## 空字符变量

不可能创建具有空值的空字符变量或常量。以下语法是不可能的 -

```
// Following is wrong in Swift 4
let char1: Character = ""
var char2: Character = ""

print("Value of char1 \(char1)")
print("Value of char2 \(char2)")

```

## 从字符串中访问字符

正如在讨论 Swift 4 的字符串时所解释的，字符串表示按指定顺序的字符值的集合。**因此，我们可以通过使用for-in**循环迭代该字符串来访问给定字符串中的各个字符-

[*现场演示*](http://tpcg.io/mFLEoV) *```
for ch in "Hello" {
   print(ch)
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
H
e
l
l
o

```

## 连接字符串与字符

以下示例演示了如何将 Swift 4 的字符与 Swift 4 的字符串连接。

[*现场演示*](http://tpcg.io/hgffuu) *```
var varA:String = "Hello "
let varB:Character = "G"

varA.append( varB )

print("Value of varC = \(varA)")

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of varC = Hello G

```***