# JSON.simple - 容器工厂

`ContainerFactory` 可用于为解析的 JSON 对象/数组创建自定义容器。首先我们需要创建一个 `ContainerFactory` 对象，然后在 `JSONParser` 的 `parse` 方法中使用它来获取所需的对象。请参阅下面的示例 -

## 例子

```java
import java.util.LinkedHashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;

import org.json.simple.parser.ContainerFactory;
import org.json.simple.parser.JSONParser;
import org.json.simple.parser.ParseException;

class JsonDemo {
   public static void main(String[] args) {
      JSONParser parser = new JSONParser();
      String text =  "{\"first\": 123, \"second\": [4, 5, 6], \"third\": 789}";
      ContainerFactory containerFactory = new ContainerFactory() {
         @Override
         public Map createObjectContainer() {
            return new LinkedHashMap<>();
         }
         @Override
         public List creatArrayContainer() {
            return new LinkedList<>();
         }
      };
      try {
         Map map = (Map)parser.parse(text, containerFactory);       
         map.forEach((k,v)->System.out.println("Key : " + k + " Value : " + v));
      } catch(ParseException pe) {
         System.out.println("position: " + pe.getPosition());
         System.out.println(pe);
      }
   }
}
```

## 输出

```
Key : first Value : 123
Key : second Value : [4, 5, 6]
Key : third Value : 789
```