# Swift - 元组

Swift 4 还引入了**元组**类型，用于将多个值分组到单个复合值中。

元组中的值可以是任何类型，并且不需要是同一类型。

例如，`("Tutorials Point", 123)` 是一个有两个值的元组，一个是字符串类型，另一个是整数类型。这是一个合法的命令。

`let ImplementError = (501, "Not Implemented")` 是当服务器上的某些内容未实现时出现的错误，它返回两个值。错误代码和描述。

您可以根据需要从任意数量的值以及任意数量的不同数据类型创建元组。

这是元组声明的语法 -
```swift
var TupleName = (Value1, value2,… any number of values)
```

这是一个元组声明 -
```swift
var error501 = (501, “Not implemented”)
```

您可以使用从 0 开始的索引号来访问元组的值。

这是访问元组值的示例 -
```swift
print(“The code is\(error501.0)”)
print(“The definition of error is\(error501.1)”)
```

您可以在声明时命名元组的变量，并且可以使用它们的名称来调用它们。
```swift
var error501 = (errorCode: 501, description: “Not Implemented”)
print(error501.errorCode)   // prints 501.
```

元组有助于从函数返回多个值。例如，Web 应用程序可能会返回类型（“String”、Int）的元组来显示加载是成功还是失败。

通过在元组中返回不同的值，我们可以根据不同的元组类型做出决定。

**注意** - 元组对于临时值很有用，不适合复杂数据。