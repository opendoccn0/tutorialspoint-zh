# Jackson注释 - @JsonCreator

* * *

`@JsonCreator`用于微调反序列化中使用的构造函数或工厂方法。我们也将使用 `@JsonProperty` 来实现相同的目的。在下面的示例中，我们通过定义所需的属性名称将不同格式的 json 与我们的类匹配。

## 示例 `@JsonCreator`

```java
import java.io.IOException; 
import java.text.ParseException;

import com.fasterxml.jackson.annotation.JsonCreator; 
import com.fasterxml.jackson.annotation.JsonProperty; 
import com.fasterxml.jackson.databind.ObjectMapper;

public class JacksonTester {
   public static void main(String args[]) throws ParseException{ 
      String json = "{\"id\":1,\"theName\":\"Mark\"}"; 
      ObjectMapper mapper = new ObjectMapper();    
      try {
         Student student = mapper 
            .readerFor(Student.class) 
            .readValue(json); 
         System.out.println(student.rollNo +", " + student.name); 
      }
      catch (IOException e) { 
         e.printStackTrace(); 
      }
   }
}
class Student {
   public String name; 
   public int rollNo;

   @JsonCreator 
   public Student(@JsonProperty("theName") String name, @JsonProperty("id") int rollNo){
      this.name = name; 
      this.rollNo = rollNo; 
   }
}
```

## 输出

```
1, Mark
```