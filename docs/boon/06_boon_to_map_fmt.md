# Boon - 前往地图

***

`ObjectMapper`类还可以用于将 json 解析为 `Map` 对象而不是 POJO 对象。

## 例子

以下示例使用 `ObjectMapper` 类将 JSON 字符串解析为 `Map` 对象。

```java
import java.util.Map;
import org.boon.json.JsonFactory;
import org.boon.json.ObjectMapper;

public class BoonTester {
   public static void main(String args[]) {
      ObjectMapper mapper = JsonFactory.create();
      String jsonString = "{\"name\":\"Mahesh\", \"age\":21}";
      Map studentMap = mapper.readValue(jsonString, Map.class);
      System.out.println("Name: " + studentMap.get("name"));
      System.out.println("Age: " + studentMap.get("age"));
   }
}
```

## 输出

输出如下 -

```
Name: Mahesh
Age: 21
```