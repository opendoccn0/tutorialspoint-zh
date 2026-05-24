# JSON.simple - 原始、对象、映射、列表

* * *

使用 JSONValue 对象，我们可以创建一个由原语、对象、映射和列表组成的 JSON。

下面的例子说明了上述概念。

## 例子

```
import java.io.IOException;
import java.util.LinkedHashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;

import org.json.simple.JSONObject;
import org.json.simple.JSONValue;

class JsonDemo {
   public static void main(String[] args) throws IOException {
      JSONObject obj = new JSONObject();

      Map m1 = new LinkedHashMap(); 
      m1.put("k11","v11");
      m1.put("k12","v12");
      m1.put("k13", "v13");

      List l1 = new LinkedList();      
      l1.add(new Integer(100));

      obj.put("m1", m1);
      obj.put("l1", l1);
      String jsonString = JSONValue.toJSONString(obj);
      System.out.println(jsonString);
   }
}

```

## 输出

```
{"m1":{"k11":"v11","k12":"v12","k13":"v13"},"l1":[100]}

```