# Spring SpEL - 关系运算符

* * *

SpEL 表达式支持关系运算符，如<、>、等于等。它还支持实例和匹配运算符。

以下示例显示了各种用例。

## 例子

[让我们更新在Spring SpEL - 创建项目](/spring_expression_language/spring_expression_language_create_project.htm)章节中创建的项目。我们正在添加/更新以下文件 -

*   **MainApp.java** - 要运行和测试的主应用程序。

**这是MainApp.java**文件的内容-

```
package com.tutorialspoint;

import java.text.ParseException;
import java.util.HashMap;
import java.util.Map;
import org.springframework.expression.EvaluationContext;
import org.springframework.expression.ExpressionParser;
import org.springframework.expression.spel.standard.SpelExpressionParser;
import org.springframework.expression.spel.support.StandardEvaluationContext;

public class MainApp {
   public static void main(String[] args) throws ParseException {
      ExpressionParser parser = new SpelExpressionParser();

      // evaluates to true
      boolean result = parser.parseExpression("2 == 2").getValue(Boolean.class);
      System.out.println(result);

      // evaluates to false
      result = parser.parseExpression("2 < -5.0").getValue(Boolean.class);
      System.out.println(result);

      // evaluates to true
      result = parser.parseExpression("'black' < 'block'").getValue(Boolean.class);
      System.out.println(result);

      // evaluates to false
      result = parser.parseExpression("'xyz' instanceof T(int)").getValue(Boolean.class);
      System.out.println(result);

      // evaluates to false
      result = parser.parseExpression("'5.0067' matches '^-?\\d+(\\.\\d{2})?$'").getValue(Boolean.class);
      System.out.println(result);
   }
}

```

## 输出

```
true
false
true
false
false

```