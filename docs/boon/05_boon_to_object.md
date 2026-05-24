# Boon - 反对

* * *

**ObjectMapper**是 Boon 库的主要参与者类。ObjectMapper 类提供了在基本 POJO（普通旧 Java 对象）之间或从通用 JSON 树模型 (JsonNode) 之间读取和写入 JSON 的功能，以及用于执行转换的相关功能。

它还具有高度可定制性，可以处理不同样式的 JSON 内容，并支持更高级的对象概念，例如多态性和对象标识。

## 例子

以下示例使用 ObjectMapper 类将 JSON 字符串解析为 Student 对象。

```
import org.boon.json.JsonFactory;
import org.boon.json.ObjectMapper;

public class BoonTester {
   public static void main(String args[]){
      ObjectMapper mapper = JsonFactory.create();
      String jsonString = "{\"name\":\"Mahesh\", \"age\":21}";

      Student student = mapper.readValue(jsonString, Student.class);
      System.out.println(student);
   }
}
class Student {
   private String name;
   private int age;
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
      return "Student [ name: "+name+", age: "+ age+ " ]";
   }
}

```

## 输出

输出如下 -

```
Student [ name: Mahesh, age: 21 ]

```