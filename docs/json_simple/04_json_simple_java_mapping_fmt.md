# JSON.simple - JAVA 映射

---

JSON.simple 在解码或解析时将实体从左侧映射到右侧，在编码时将实体从右侧映射到左侧。

| JSON | 爪哇 |
|------|------|
| 细绳 | `java.lang.String` |
| 数字 | `java.lang.Number` |
| 真&#124;假 | `java.lang.布尔值` |
| 无效的 | 无效的 |
| 大批 | `java.util.List` |
| 目的 | `java.util.Map` |

解码时，`java.util.List`的默认具体类是`org.json.simple.JSONArray`，`java.util.Map`的默认具体类是`org.json.simple.JSONObject`。