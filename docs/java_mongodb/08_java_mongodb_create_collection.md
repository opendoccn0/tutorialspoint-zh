# Java 和 MongoDB - 创建集合

* * *

要删除数据库，您可以使用**MongoDatabse.createCollection()**方法在数据库中创建集合。

```
// Creating a Mongo client 
MongoClient mongoClient = MongoClients.create();

// Connect the database	   
MongoDatabase database = mongoClient.getDatabase("myDb");

// Create the collection
database.createCollection("sampleCollection");

```

## 例子

以下是创建集合的代码片段 -

```
import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoClients;
import com.mongodb.client.MongoDatabase;

public class Tester {
   public static void main(String[] args) {
      // Creating a Mongo client 
      MongoClient mongoClient = MongoClients.create("mongodb://localhost:27017");

      // Connect to database
      MongoDatabase database = mongoClient.getDatabase("myDb");

      // Create the collection
      database.createCollection("sampleCollection");
      System.out.println("Collection created.");
   }
}

```

现在，让我们编译并运行上面的程序，如下所示。

```
$javac Tester.java 
$java Tester

```

## 输出

执行时，上面的程序会给出以下输出。

```
Collection created.

```