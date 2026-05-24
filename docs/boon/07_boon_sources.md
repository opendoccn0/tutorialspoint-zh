# Boon - 来源

* * *

**ObjectMapper**类可用于解析来自不同来源的 json。它可以使用以下来源来解析 JSON。

*   字节数组

*   字符数组

*   文件

*   读者班

*   输入流类

*   细绳

## 例子

以下示例使用 ObjectMapper 类将 JSON 字符数组解析为 Map 对象。

```
import java.util.Map;
import org.boon.json.JsonFactory;
import org.boon.json.ObjectMapper;

public class BoonTester {
   public static void main(String args[]){
      ObjectMapper mapper = JsonFactory.create();
      String jsonString = "{\"name\":\"Mahesh\", \"age\":21}";
      char[] jsonCharAray = jsonString.toCharArray();
      Map studentMap = mapper.readValue(jsonCharAray, Map.class);
      System.out.println("Name: " + studentMap.get("name"));
      System.out.println("Age: " + studentMap.get("age"));
   }
}

```

## 输出

您将看到以下输出 -

```
Name: Mahesh
Age: 21

```