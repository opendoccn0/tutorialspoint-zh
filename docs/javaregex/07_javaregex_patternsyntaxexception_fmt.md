# Java 正则表达式 - PatternSyntaxException 类

## 介绍

`java.util.regex.PatternSyntaxException` 类表示抛出的未经检查的异常，以指示正则表达式模式中的语法错误。

## 类声明

以下是 `java.util.regex.PatternSyntaxException` 类的声明：

```java
public class PatternSyntaxException
   extends IllegalArgumentException
```

## 构造函数

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `PatternSyntaxException(String desc, String regex, int index)` 构造该类的一个新实例。 |

## 类方法

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | `String getDescription()` 检索错误的描述。 |
| 2 | `int getIndex()` 检索错误索引。 |
| 3 | `String getMessage()` 返回一个多行字符串，其中包含语法错误及其索引的描述、错误的正则表达式模式以及模式内错误索引的可视指示。 |
| 4 | `String getPattern()` 检索错误的正则表达式模式。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Throwable`
*   `java.lang.Object`

## 例子

以下示例显示 `java.util.regex.PatternSyntaxException` 类方法的用法。

[现场演示](http://tpcg.io/rqAJqj)

```java
package com.tutorialspoint;

import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.regex.PatternSyntaxException;

public class PatternSyntaxExceptionDemo {
   private static String REGEX = "[";
   private static String INPUT = "The dog says meow " + "All dogs say meow.";
   private static String REPLACE = "cat";

   public static void main(String[] args) {
      try{
         Pattern pattern = Pattern.compile(REGEX);

         // get a matcher object
         Matcher matcher = pattern.matcher(INPUT); 
         INPUT = matcher.replaceAll(REPLACE);
      } catch(PatternSyntaxException e){
         System.out.println("PatternSyntaxException: ");
         System.out.println("Description: "+ e.getDescription());
         System.out.println("Index: "+ e.getIndex());
         System.out.println("Message: "+ e.getMessage());
         System.out.println("Pattern: "+ e.getPattern());
      }
   }
}
```

让我们编译并运行上面的程序，这将产生以下结果：

```
PatternSyntaxException: 
Description: Unclosed character class
Index: 0
Message: Unclosed character class near index 0
[
^
Pattern: [
```