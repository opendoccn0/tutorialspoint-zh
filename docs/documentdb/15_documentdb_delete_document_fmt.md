# DocumentDB - 删除文档

---

在本章中，我们将学习如何从 DocumentDB 帐户中删除文档。使用 Azure 门户，您可以通过在文档资源管理器中打开文档并单击“删除”选项来轻松删除任何文档。

![删除文档](img/f68b9c5dabc65a7a87f47c9d2352caa3.png)

![删除文档对话框](img/a485bb9b7c89fbcbe52b0771f0cc0124.png)

它将显示确认消息。现在按“是”按钮，您将看到该文档在您的 DocumentDB 帐户中不再可用。

现在，当您想使用 .Net SDK 删除文档时。

**步骤 1** - 这与我们之前看到的模式相同，我们将首先查询以获取每个新文档的自链接。我们在这里不使用 `SELECT *`，它会返回完整的文档，而我们不需要。

**步骤 2** - 相反，我们只是将 `SelfLink` 选择到列表中，然后一次为每个 `SelfLink` 调用 `DeleteDocumentAsync`，以从集合中删除文档。

```csharp
private async static Task DeleteDocuments(DocumentClient client) {
   Console.WriteLine();
   Console.WriteLine(">>> Delete Documents <<<");
   Console.WriteLine();
   Console.WriteLine("Quering for documents to be deleted");

   var sql =
      "SELECT VALUE c._self FROM c WHERE STARTSWITH(c.name, 'New Customer') = true";

   var documentLinks =
      client.CreateDocumentQuery<string>(collection.SelfLink, sql).ToList();

   Console.WriteLine("Found {0} documents to be deleted", documentLinks.Count);

   foreach (var documentLink in documentLinks) {
      await client.DeleteDocumentAsync(documentLink);
   }

   Console.WriteLine("Deleted {0} new customer documents", documentLinks.Count);
   Console.WriteLine();
}
```

**步骤 3** - 现在让我们从 `CreateDocumentClient` 任务中调用上面的 `DeleteDocuments`。

```csharp
private static async Task CreateDocumentClient() {
   // Create a new instance of the DocumentClient 
   using (var client = new DocumentClient(new Uri(EndpointUrl), AuthorizationKey)) {
      database = client.CreateDatabaseQuery("SELECT * FROM c WHERE c.id = 'myfirstdb'").AsEnumerable().First();

      collection = client.CreateDocumentCollectionQuery(database.CollectionsLink,
         "SELECT * FROM c WHERE c.id = 'MyCollection'").AsEnumerable().First();

      await DeleteDocuments(client); 
   } 
}
```

执行上述代码时，您将收到以下输出。

```
***** Delete Documents *****  
Quering for documents to be deleted 
Found 2 documents to be deleted 
Deleted 2 new customer documents
```