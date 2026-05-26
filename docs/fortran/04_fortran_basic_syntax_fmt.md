# Fortran - 基本语法

Fortran 程序由程序单元的集合组成，例如主程序、模块和外部子程序或过程。

每个程序包含一个主程序，并且可能包含也可能不包含其他程序单元。主程序的语法如下 -

```fortran
program program_name
implicit none      

! type declaration statements      
! executable statements  

end program program_name
```

## 一个简单的 Fortran 程序

让我们编写一个程序，将两个数字相加并打印结果 -

[现场演示](http://tpcg.io/xweZ2Z)

```fortran
program addNumbers

! This simple program adds two numbers
   implicit none

! Type declarations
   real :: a, b, result

! Executable statements
   a = 12.0
   b = 15.0
   result = a + b
   print *, 'The total is ', result

end program addNumbers
```

当您编译并执行上述程序时，它会产生以下结果 -

```
The total is 27.0000000    
```

请注意 -

*   所有 Fortran 程序都以关键字`program`开头，以关键字`end program`结束，后跟程序名称。
*   `implicit none`语句允许编译器检查所有变量类型是否已正确声明。您必须始终在每个程序开始时使用`implicit none`。
*   Fortran 中的注释以感叹号 (!) 开头，因为此后的所有字符（字符串中除外）都会被编译器忽略。
*   `print *`命令在屏幕上显示数据。
*   代码行缩进是保持程序可读的好习惯。
*   Fortran 允许大写和小写字母。Fortran 不区分大小写，字符串文字除外。

## 基本

Fortran 的**基本字符集**包含-

*   字母 A ... Z 和 a ... z
*   数字 0 ... 9
*   下划线 (_) 字符
*   特殊字符 = : + 空白 - * / ( ) [ ] , . $'！“%&;<>?

**令牌**由基本字符集中的字符组成。标记可以是关键字、标识符、常量、字符串文字或符号。

程序语句由标记组成。

## 标识符

标识符是用于标识变量、过程或任何其他用户定义项的名称。Fortran 中的名称必须遵循以下规则 -

*   它不能超过 31 个字符。
*   它必须由字母数字字符（字母表中的所有字母和数字 0 到 9）和下划线 (_) 组成。
*   名称的第一个字符必须是字母。
*   名称不区分大小写

## 关键词

关键字是为该语言保留的特殊单词。这些保留字不能用作标识符或名称。

下表列出了 Fortran 关键字 -

| 非 I/O 关键字 | | | | |
| :--- | :--- | :--- | :--- | :--- |
| `allocatable` | `allocate` | `assignment` | `block data` | `call` |
| `case` | `character` | `common` | `complex` | `contains` |
| `continue` | `cycle` | `data` | `deallocate` | `default` |
| `do` | `double precision` | `else` | `elseif` | `elsewhere` |
| `end block data` | `end do` | `end function` | `end if` | `end interface` |
| `end module` | `end program` | `end select` | `end subroutine` | `end type` |
| `end where` | `entry` | `equivalence` | `exit` | `external` |
| `function` | `goto` | `if` | `implicit` | `in` |
| `inout` | `integer` | `intent` | `interface` | `intrinsic` |
| `kind` | `len` | `logical` | `module` | `namelist` |
| `nullify` | `only` | `operator` | `optional` | `out` |
| `parameter` | `pause` | `pointer` | `private` | `program` |
| `public` | `real` | `recursive` | `result` | `return` |
| `save` | `select case` | `stop` | `subroutine` | `target` |
| `then` | `type` | `type()` | `use` | `where` |
| `while` | | | | |
| **I/O相关关键字** | | | | |
| `backspace` | `close` | `endfile` | `format` | `inquire` |
| `open` | `print` | `read` | `rewind` | `write` |