# Rust - HelloWorld 示例

* * *

本章通过**HelloWorld**示例讲解Rust语言的基本语法。

*   创建**HelloWorld-App**文件夹并导航到终端上的该文件夹

```
C:\Users\Admin>mkdir HelloWorld-App
C:\Users\Admin>cd HelloWorld-App
C:\Users\Admin\HelloWorld-App>

```

*   要创建 Rust 文件，请执行以下命令 -

```
C:\Users\Admin\HelloWorld-App>notepad Hello.rs

```

Rust 程序文件的扩展名为 .rs。上面的命令创建一个空文件**Hello.rs**并在记事本中打开它。将下面给出的代码添加到该文件中 -

```
fn
main(){
   println!("Rust says Hello to TutorialsPoint !!");
}

```

上面的程序定义了一个函数 main *fn main()*。*fn*关键字用于定义函数。main *()*是一个预定义函数，充当程序的入口点。*打印！*是 Rust 中预定义的宏。它用于将字符串（此处为 Hello）打印到控制台。宏调用始终标有感叹号 – *!* 。

*   使用**rustc**编译**Hello.rs**文件。

 **```
C:\Users\Admin\HelloWorld-App>rustc Hello.rs

```

程序编译成功后，会生成一个可执行文件（ *file_name.exe ）。*要验证是否生成*.exe文件，请执行以下命令。*

```
C:\Users\Admin\HelloWorld-App>dir
//lists the files in folder
Hello.exe
Hello.pdb
Hello.rs

```

*   执行 Hello.exe 文件并验证输出。

## 什么是宏？

Rust 提供了一个强大的宏系统，允许元编程。正如您在前面的示例中所看到的，宏看起来像函数，只是它们的名称以 bang(!) 结尾，但宏不是生成函数调用，而是扩展为与程序其余部分一起编译的源代码。因此，与函数不同，它们为程序提供了更多运行时功能。宏是函数的扩展版本。

### 使用 println! 宏语法

```
println!(); // prints just a newline
println!("hello ");//prints hello
println!("format {} arguments", "some"); //prints format some arguments

```

### Rust 中的评论

注释是提高程序可读性的一种方法。注释可用于包含有关程序的附加信息，例如代码作者、有关函数/构造的提示等。编译器会忽略注释。

Rust 支持以下类型的注释 -

*   单行注释 ( // ) - // 和行尾之间的任何文本都被视为注释

*   多行注释 (/* */) - 这些注释可能跨越多行。

### 例子

```
//this is single line comment

/* This is a
   Multi-line comment
*/

```

### 在线执行

[Rust 程序可以通过Tutorialspoint Coding Ground](/compile_rust_online.php)在线执行。在编辑器选项卡中编写*HelloWorld*程序，然后单击执行查看结果。

![在线执行](img/becfa759e47b31f03215156891805529.png)**