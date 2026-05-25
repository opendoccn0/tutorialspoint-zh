# Boon - @JsonIgnore

@JsonIgnore 在字段级别使用来标记要忽略的属性或属性列表。

## 示例 - @JsonIgnore

以下示例适用于`@JsonIgnore` -

```java
import org.boon.json.JsonFactory;
import org.boon.json.ObjectMapper;
import org.boon.json.annotations.JsonIgnore;

public class BoonTester {
   public static void main(String args[]) {
      ObjectMapper mapper = JsonFactory.create();      
      Student student = new Student(1,11,"1ab","Mark");  
      String jsonString = mapper.writeValueAsString(student);
      System.out.println(jsonString);    
   }
}
class Student {
   public int id;
   @JsonIgnore
   public String systemId;
   public int rollNo;
   public String name;

   Student(int id, int rollNo, String systemId, String name) {
      this.id = id;
      this.systemId = systemId;
      this.rollNo = rollNo;
      this.name = name;
   }
}
```

## 输出

您将看到以下输出 -

```json
{"id":1,"rollNo":11,"name":"Mark"}
```