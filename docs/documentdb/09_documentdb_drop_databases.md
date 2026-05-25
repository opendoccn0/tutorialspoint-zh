# DocumentDB - 删除数据库

* * *

您可以使用 .Net SDK 从门户以及代码中删除一个或多个数据库。在这里，我们将逐步讨论如何删除 DocumentDB 中的数据库。

**步骤 1** - 转到 Azure 门户上的 DocumentDB 帐户。为了演示的目的，我添加了两个数据库，如下面的屏幕截图所示。

![删除数据库](img/d31c5270639d55180728e60895ef7bea.png)

**步骤 2** - 要删除任何数据库，您需要单击该数据库。让我们选择tempdb，您将看到以下页面，选择“删除数据库”选项。

![删除数据库](img/fefdd10ceaede72da050876710a48237.png)

**步骤 3** - 它将显示确认消息，现在单击“是”按钮。

![确认信息](img/d6f0c60345fb75a5f07ad8f7b5203ceb.png)

您将看到仪表板中不再提供 tempdb。

![临时数据库已删除](img/fb2070865d9cd2697f9fca9f47f931ac.png)

您还可以使用 .Net SDK 从代码中删除数据库。执行以下操作步骤。

**步骤 1** - 让我们通过指定要删除的数据库的 ID 来删除数据库，但我们需要其 SelfLink。

**步骤 2** - 我们像以前一样调用 CreateDatabaseQuery，但这次我们实际上提供一个查询来仅返回 ID 为 tempdb1 的一个数据库。

```
private async static Task DeleteDatabase(DocumentClient client) {
   Console.WriteLine("******** Delete Database ********");
   Database database = client
      .CreateDatabaseQuery("SELECT * FROM c WHERE c.id = 'tempdb1'")
      .AsEnumerable()
      .First();
   await client.DeleteDatabaseAsync(database.SelfLink);
}

```

**步骤 3** - 这次，我们可以调用 AsEnumerable 而不是 ToList()，因为我们实际上不需要列表对象。只期望结果，调用 AsEnumerable 就足够了，这样我们就可以使用 First() 获取查询返回的第一个数据库对象。这是 tempdb1 的数据库对象，它有一个 SelfLink，我们可以使用它来调用删除数据库的 DeleteDatabaseAsync。

**步骤 4** - 在实例化 DocumentClient 后，您还需要从 CreateDocumentClient 任务调用 DeleteDatabase 任务。

**步骤 5** - 要在删除指定数据库后查看数据库列表，让我们再次调用 GetDatabases 方法。

```
using (var client = new DocumentClient(new Uri(EndpointUrl), AuthorizationKey)) {
   //await CreateDatabase(client);

   GetDatabases(client);
   await DeleteDatabase(client);
   GetDatabases(client); 
} 

```

以下是迄今为止完整的 Program.cs 文件。

```
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

using Microsoft.Azure.Documents;
using Microsoft.Azure.Documents.Client;
using Microsoft.Azure.Documents.Linq;
using Newtonsoft.Json;

namespace DocumentDBDemo {

   class Program {

      private const string EndpointUrl = "https://azuredocdbdemo.documents.azure.com:443/";

      private const string AuthorizationKey = "BBhjI0gxdVPdDbS4diTjdloJq7Fp4L5RO/
         StTt6UtEufDM78qM2CtBZWbyVwFPSJIm8AcfDu2O+AfV T+TYUnBQ==";

      static void Main(string[] args) {
         try {
            CreateDocumentClient().Wait();
         } catch (Exception e) {
            Exception baseException = e.GetBaseException();
            Console.WriteLine("Error: {0}, Message: {1}", e.Message, baseException.Message);
         }
         Console.ReadKey();
      }

      private static async Task CreateDocumentClient() {
         // Create a new instance of the DocumentClient
         using (var client = new DocumentClient(new Uri(EndpointUrl), AuthorizationKey)) {
            //await CreateDatabase(client);
            GetDatabases(client);
            await DeleteDatabase(client);
            GetDatabases(client);
         }
      }

      private async static Task CreateDatabase(DocumentClient client) {
         Console.WriteLine();
         Console.WriteLine("******** Create Database *******");

         var databaseDefinition = new Database { Id = "mynewdb" };
         var result = await client.CreateDatabaseAsync(databaseDefinition);
         var database = result.Resource;

         Console.WriteLine(" Database Id: {0}; Rid: {1}",
            database.Id, database.ResourceId);
         Console.WriteLine("******** Database Created *******");
      }

      private static void GetDatabases(DocumentClient client) {
         Console.WriteLine();
         Console.WriteLine();
         Console.WriteLine("******** Get Databases List ********");

         var databases = client.CreateDatabaseQuery().ToList();

         foreach (var database in databases) {
            Console.WriteLine(" Database Id: {0}; Rid: {1}", database.Id,
               database.ResourceId);
         }

         Console.WriteLine();
         Console.WriteLine("Total databases: {0}", databases.Count);
      }

      private async static Task DeleteDatabase(DocumentClient client) {
         Console.WriteLine();
         Console.WriteLine("******** Delete Database ********");

         Database database = client
            .CreateDatabaseQuery("SELECT * FROM c WHERE c.id = 'tempdb1'")
            .AsEnumerable()
            .First();
         await client.DeleteDatabaseAsync(database.SelfLink);
      }

   }
}

```

编译并执行上述代码后，您将收到以下输出，其中包含三个数据库的数据库和资源 ID 以及数据库总数。

```
******** Get Databases List ******** 
 Database Id: myfirstdb; Rid: Ic8LAA== 
 Database Id: mynewdb; Rid: ltpJAA== 
 Database Id: tempdb1; Rid: 06JjAA==

Total databases: 3  

******** Delete Database ******** 

******** Get Databases List ******** 
 Database Id: myfirstdb; Rid: Ic8LAA== 
 Database Id: mynewdb; Rid: ltpJAA==

Total databases: 2 

```

删除数据库后，最后您还会看到DocumentDB帐户中只剩下两个数据库。