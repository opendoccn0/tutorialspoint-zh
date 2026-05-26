# DocumentDB - 数据类型

JSON 或 JavaScript 对象表示法是一种轻量级的基于文本的开放标准，专为人类可读的数据交换而设计，也易于机器解析和生成。JSON 是 DocumentDB 的核心。我们通过线路传输 JSON，将 JSON 存储为 JSON，并为 JSON 树建立索引，以允许查询完整的 JSON 文档。

JSON 格式支持以下数据类型 -

| 编号 | 类型和描述 |
| --- | --- |
| 1 | **数字** JavaScript 中的双精度浮点格式 |
| 2 | **细绳** 带反斜杠转义的双引号 Unicode |
| 3 | **布尔值** 对或错 |
| 4 | **大批** 值的有序序列 |
| 5 | **价值** 它可以是字符串、数字、true 或 false、null 等。 |
| 6 | **目的** 键：值对的无序集合 |
| 7 | **空白** 它可以在任何一对令牌之间使用 |
| 8 | **无效的** 空的 |

让我们看一个简单的 `DateTime` 类型示例。将出生日期添加到 `Customer` 类别中。

```csharp
public class Customer {
   [JsonProperty(PropertyName = "id")] 
   public string Id { get; set; }

   // Must be nullable, unless generating unique values for new clients on client  
   [JsonProperty(PropertyName = "name")] 
   public string Name { get; set; }

   [JsonProperty(PropertyName = "address")] 
   public Address Address { get; set; }

   [JsonProperty(PropertyName = "birthDate")] 
   public DateTime BirthDate { get; set; } 
}
```

我们可以使用 `DateTime` 进行存储、检索和查询，如以下代码所示。

```csharp
private async static Task CreateDocuments(DocumentClient client) {
   Console.WriteLine(); 
   Console.WriteLine("**** Create Documents ****"); 
   Console.WriteLine();

   var document3Definition = new Customer { 
      Id = "1001", 
      Name = "Luke Andrew",

      Address = new Address { 
         AddressType = "Main Office", 
         AddressLine1 = "123 Main Street", 
         Location = new Location {
            City = "Brooklyn",
            StateProvinceName = "New York" 
         }, 
         PostalCode = "11229",
         CountryRegionName = "United States" 
      },

      BirthDate = DateTime.Parse(DateTime.Today.ToString()), 
   };

   Document document3 = await CreateDocument(client, document3Definition); 
   Console.WriteLine("Created document {0} from typed object", document3.Id); 
   Console.WriteLine(); 
}
```

当上面的代码被编译并执行并创建文档时，您将看到现在添加了出生日期。

```
**** Create Documents ****  
Created new document: 1001 
{ 
   "id": "1001", 
   "name": "Luke Andrew", 
   "address": { 
      "addressType": "Main Office", 
      "addressLine1": "123 Main Street", 
      "location": { 
         "city": "Brooklyn", 
         "stateProvinceName": "New York" 
      }, 
      "postalCode": "11229", 
      "countryRegionName": "United States" 
   }, 
   "birthDate": "2015-12-14T00:00:00", 
   "_rid": "Ic8LAMEUVgAKAAAAAAAAAA==", 
   "_ts": 1450113676, 
   "_self": "dbs/Ic8LAA==/colls/Ic8LAMEUVgA=/docs/Ic8LAMEUVgAKAAAAAAAAAA==/", 
   "_etag": "\"00002d00-0000-0000-0000-566efa8c0000\"", 
   "_attachments": "attachments/" 
} 
Created document 1001 from typed object
```