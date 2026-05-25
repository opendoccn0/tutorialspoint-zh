# Spring SpEL - 三元运算符

* * *

SpEL 表达式支持三元运算符来执行 if-then-else 逻辑。

以下示例显示了各种用例。

## 例子

[让我们更新在Spring SpEL - 创建项目](/spring_expression_language/spring_expression_language_create_project.htm)章节中创建的项目。我们正在添加/更新以下文件 -

*   **MainApp.java** - 要运行和测试的主应用程序。

**这是MainApp.java**文件的内容-

```
package com.tutorialspoint;

import java.text.ParseException;
import org.springframework.expression.ExpressionParser;
import org.springframework.expression.spel.standard.SpelExpressionParser;

public class MainApp {
   public static void main(String[] args) throws ParseException {
      ExpressionParser parser = new SpelExpressionParser();

      String result = parser.parseExpression("true ? 'Yes' : 'No'").getValue(String.class);
      System.out.println(result);

      result = parser.parseExpression("false ? 'Yes' : 'No'").getValue(String.class);
      System.out.println(result);
   }
}

```

## 输出

```
Yes
No

```