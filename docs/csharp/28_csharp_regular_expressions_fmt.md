# C# - 正则表达式

**正则表达式**是可以与输入文本进行匹配的模式。.Net 框架提供了允许此类匹配的正则表达式引擎。模式由一个或多个字符文字、运算符或结构组成。

## 用于定义正则表达式的构造

有多种类别的字符、运算符和结构可让您定义正则表达式。单击以下链接查找这些构造。

*   [字符转义](/csharp/csharp_character_escapes.htm "csharp 字符转义正则表达式")
*   [字符类](/csharp/csharp_character_classes.htm "csharp 字符类正则表达式")
*   [锚](/csharp/csharp_anchors.htm "csharp 锚定正则表达式")
*   [分组构造](/csharp/csharp_grouping_constructs.htm "csharp分组构造正则表达式")
*   [量词](/csharp/csharp_quantifiers.htm "csharp 量词正则表达式")
*   [反向引用构造](/csharp/csharp_backreference_constructs.htm "csharp反向引用构造正则表达式")
*   [交替构造](/csharp/csharp_alternation_constructs.htm "csharp交替构造正则表达式")
*   [替补](/csharp/csharp_substitutions.htm "csharp 替换正则表达式")
*   [杂项构造](/csharp/csharp_miscellaneous_constructs.htm "csharp杂项构造正则表达式")

## 正则表达式类

`Regex` 类用于表示正则表达式。它有以下常用方法：

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `public bool IsMatch(string input)` 指示 `Regex` 构造函数中指定的正则表达式是否在指定的输入字符串中找到匹配项。 |
| 2 | `public bool IsMatch(string input, int startat)` 指示 `Regex` 构造函数中指定的正则表达式是否在指定输入字符串中从字符串中指定的起始位置开始找到匹配项。 |
| 3 | `public static bool IsMatch(string input, string pattern)` 指示指定的正则表达式是否在指定的输入字符串中找到匹配项。 |
| 4 | `public MatchCollection Matches(string input)` 在指定的输入字符串中搜索所有出现的正则表达式。 |
| 5 | `public string Replace(string input, string replacement)` 在指定的输入字符串中，将与正则表达式模式匹配的所有字符串替换为指定的替换字符串。 |
| 6 | `public string[] Split(string input)` 将输入字符串拆分为子字符串数组，其位置由 `Regex` 构造函数中指定的正则表达式模式定义。 |

有关方法和属性的完整列表，请阅读有关 C# 的 Microsoft 文档。

## 实施例1

以下示例匹配以 'S' 开头的单词：

[现场演示](http://tpcg.io/mZyewS)

```csharp
using System;
using System.Text.RegularExpressions;

namespace RegExApplication {
   class Program {
      private static void showMatch(string text, string expr) {
         Console.WriteLine("The Expression: " + expr);
         MatchCollection mc = Regex.Matches(text, expr);

         foreach (Match m in mc) {
            Console.WriteLine(m);
         }
      }
      static void Main(string[] args) {
         string str = "A Thousand Splendid Suns";

         Console.WriteLine("Matching words that start with 'S': ");
         showMatch(str, @"\bS\S*");
         Console.ReadKey();
      }
   }
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
Matching words that start with 'S':
The Expression: \bS\S*
Splendid
Suns
```

## 实施例2

以下示例匹配以“m”开头并以“e”结尾的单词：

[现场演示](http://tpcg.io/fq2Hkf)

```csharp
using System;
using System.Text.RegularExpressions;

namespace RegExApplication {
   class Program {
      private static void showMatch(string text, string expr) {
         Console.WriteLine("The Expression: " + expr);
         MatchCollection mc = Regex.Matches(text, expr);

         foreach (Match m in mc) {
            Console.WriteLine(m);
         }
      }
      static void Main(string[] args) {
         string str = "make maze and manage to measure it";

         Console.WriteLine("Matching words start with 'm' and ends with 'e':");
         showMatch(str, @"\bm\S*e\b");
         Console.ReadKey();
      }
   }
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
Matching words start with 'm' and ends with 'e':
The Expression: \bm\S*e\b
make
maze
manage
measure
```

## 实施例3

此示例替换了额外的空白：

[现场演示](http://tpcg.io/uyH2o4)

```csharp
using System;
using System.Text.RegularExpressions;

namespace RegExApplication {
   class Program {
      static void Main(string[] args) {
         string input = "Hello   World   ";
         string pattern = "\\s+";
         string replacement = " ";

         Regex rgx = new Regex(pattern);
         string result = rgx.Replace(input, replacement);

         Console.WriteLine("Original String: {0}", input);
         Console.WriteLine("Replacement String: {0}", result);    
         Console.ReadKey();
      }
   }
}
```

当上面的代码被编译并执行时，它会产生以下结果：

```
Original String: Hello   World   
Replacement String: Hello World   
```