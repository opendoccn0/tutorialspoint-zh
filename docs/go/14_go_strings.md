# Go - 字符串

* * *

字符串在 Go 编程中广泛使用，是只读的字节切片。在 Go 编程语言中，字符串是**切片**。Go平台提供了各种库来操作字符串。

*   统一码
*   正则表达式
*   字符串

## 创建字符串

创建字符串最直接的方法是编写 -

```
var greeting = "Hello world!"

```

每当在代码中遇到字符串文字时，编译器都会创建一个字符串对象，其值在本例中为“Hello world!”。

字符串文字包含称为 runes 的有效 UTF-8 序列。字符串保存任意字节。

[*现场演示*](http://tpcg.io/qajrxZ) *```
package main

import "fmt"

func main() {
   var greeting =  "Hello world!"

   fmt.Printf("normal string: ")
   fmt.Printf("%s", greeting)
   fmt.Printf("\n")
   fmt.Printf("hex bytes: ")

   for i := 0; i < len(greeting); i++ {
       fmt.Printf("%x ", greeting[i])
   }

   fmt.Printf("\n")
   const sampleText = "\xbd\xb2\x3d\xbc\x20\xe2\x8c\x98" 

   /*q flag escapes unprintable characters, with + flag it escapses non-ascii 
   characters as well to make output unambigous */
   fmt.Printf("quoted string: ")
   fmt.Printf("%+q", sampleText)
   fmt.Printf("\n")  
}

```

这将产生以下结果 -

```
normal string: Hello world!
hex bytes: 48 65 6c 6c 6f 20 77 6f 72 6c 64 21 
quoted string: "\xbd\xb2=\xbc \u2318"

```

**注意**- 字符串文字是不可变的，因此一旦创建字符串文字就无法更改。

## 字符串长度

len(str) 方法返回字符串文字中包含的字节数。

[*现场演示*](http://tpcg.io/gy1GOC) *```
package main

import "fmt"

func main() {
   var greeting =  "Hello world!"

   fmt.Printf("String Length is: ")
   fmt.Println(len(greeting))  
}

```

这将产生以下结果 -

```
String Length is : 12

```

## 连接字符串

strings 包包含一个用于连接多个字符串的方法**join** -

```
strings.Join(sample, " ")

```

连接将数组的元素连接起来以创建单个字符串。第二个参数是分隔符，放置在数组元素之间。

让我们看下面的例子 -

```
package main

import ("fmt" "math" )"fmt" "strings")

func main() {
   greetings :=  []string{"Hello","world!"}   
   fmt.Println(strings.Join(greetings, " "))
}

```

这将产生以下结果 -

```
Hello world!

```**