# Jackson - 数据绑定

数据绑定 API 用于使用属性访问器或使用注释将 JSON 与 POJO（普通旧 Java 对象）相互转换。它有两种类型。

*   **简单数据绑定**- 将 JSON 与 Java 映射、列表、字符串、数字、布尔值和空对象相互转换。
*   **完整数据绑定**- 将 JSON 与任何 JAVA 类型相互转换。

`ObjectMapper` 读取/写入两种类型数据绑定的 JSON。数据绑定是最方便的方法，类似于 XML 的 JAXB 解析器。

## 简单的数据绑定

简单数据绑定是指将 JSON 映射到 JAVA Core 数据类型。下表说明了 JSON 类型与 Java 类型之间的关系。

| 先生。没有。 | JSON 类型 | Java类型 |
| --- | --- | --- |
| 1 | 目的 | `LinkedHashMap<String, Object>` |
| 2 | 大批 | `ArrayList<Object>` |
| 3 | 细绳 | `String` |
| 4 | 完整号码 | `Integer`, `Long` 或 `BigInteger` |
| 5 | 分数 | `Double`/`BigDecimal` |
| 6 | 真实 &#124; 错误的 | `Boolean` |
| 7 | 无效的 | `null` |

让我们看看简单的数据绑定的实际应用。在这里，我们将 JAVA 基本类型直接映射到 JSON，反之亦然。

在`C:\>Jackson_WORKSPACE`中创建一个名为`JacksonTester`的 java 类文件。

*文件：`JacksonTester.java`*

```java
import java.io.File;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;

import com.fasterxml.jackson.core.JsonParseException;
import com.fasterxml.jackson.databind.JsonMappingException;
import com.fasterxml.jackson.databind.ObjectMapper;

public class JacksonTester {
   public static void main(String args[]){
      JacksonTester tester = new JacksonTester();
         try {
            ObjectMapper mapper = new ObjectMapper();

            Map<String,Object> StudentDataMap = new HashMap<String,Object>();
            int[] marks = {1,2,3};

            Student student = new Student();
            student.setAge(10);
            student.setName("Mahesh");
            // JAVA 对象
            StudentDataMap.put("student", student);
            // JAVA 字符串
            StudentDataMap.put("name", "Mahesh Kumar");
            // JAVA 布尔值
            StudentDataMap.put("verified", Boolean.FALSE);
            // 大批
            StudentDataMap.put("marks", marks);

            mapper.writeValue(new File("student.json"), StudentDataMap);
            //结果student.json
            //{
            // "student":{"name":"Mahesh","age":10},
            // "marks":[1,2,3],
            // "verified":false,
            // "name":"Mahesh Kumar"
            //}
            StudentDataMap = mapper.readValue(new File("student.json"), Map.class);

            System.out.println(studentDataMap.get("student"));
            System.out.println(studentDataMap.get("name"));
            System.out.println(studentDataMap.get("verified"));
            System.out.println(studentDataMap.get("marks"));
      } catch (JsonParseException e) {
         e.printStackTrace();
      } catch (JsonMappingException e) {
         e.printStackTrace();
      } catch (IOException e) {
            e.printStackTrace();
      }
   }
}

class Student {
   private String name;
   private Integer age;
   public Student(){}
   public String getName() {
      return name;
   }
   public void setName(String name) {
      this.name = name;
   }
   public int getAge() {
      return age;
   }
   public void setAge(int age) {
      this.age = age;
   }
   public String toString(){
      return "Student[ name:"+name+", age:"+age+"]";
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示：

```
C:\Jackson_WORKSPACE>javac JacksonTester.java
```

现在运行`jacksonTester`查看结果：

```
C:\Jackson_WORKSPACE>java JacksonTester
```

验证输出

```
{name=Mahesh, age=10}
Mahesh Kumar
false
[1, 2, 3]
```

[完整的数据绑定](/jackson/jackson_full_data_binding.htm)

[与泛型的数据绑定](/jackson/jackson_data_binding_generics.htm)