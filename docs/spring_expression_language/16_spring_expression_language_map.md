# Spring SpEL - 地图

* * *

SpEL表达式支持访问map。

以下示例显示了各种用例。

## 例子

[让我们更新在Spring SpEL - 创建项目](/spring_expression_language/spring_expression_language_create_project.htm)章节中创建的项目。我们正在添加/更新以下文件 -

*   **Employee.java** - 员工类。

*   **MainApp.java** - 要运行和测试的主应用程序。

**这是Employee.java**文件的内容-

```
package com.tutorialspoint;

import java.util.Map;

public class Employee {
   private Map<String, String> offices;
   public Map<String, String> getOffices() {
      return offices;
   }
   public void setOffices(Map<String, String> offices) {
      this.offices = offices;
   }
}

```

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
      Employee employee = new Employee();
      Map<String, String> officeMap = new HashMap();
      officeMap.put("IN", "Hyderabad");
      officeMap.put("UK", "London");

      employee.setOffices(officeMap);
      EvaluationContext employeeContext = new StandardEvaluationContext(employee);

      // evaluates to "Hyderabad"
      String city = parser.parseExpression("offices['IN']").getValue(employeeContext, String.class);
      System.out.println(city);
   }
}

```

## 输出

```
Hyderabad

```