# Java 和 MongoDB - 连接数据库

* * *

连接数据库时，需要指定数据库名称，如果数据库不存在，MongoDB会自动创建。

```
MongoDatabase database = mongo.getDatabase("myDb");

```

## 例子

以下是连接到数据库的代码片段 -

```
import com.mongodb.MongoCredential;
import com.mongodb.client.MongoClient;
import com.mongodb.client.MongoClients;
import com.mongodb.client.MongoDatabase;

public class Tester {
   public static void main(String[] args) {
      // Creating a Mongo client 
      MongoClient mongoClient = MongoClients.create("mongodb://localhost:27017");
      MongoDatabase database = mongo.getDatabase("myDb");

      // Creating Credentials 
      MongoCredential credential; 
      credential = MongoCredential.createCredential("sampleUser", "myDb", "password".toCharArray());

      System.out.println("Credentials ::"+ credential);  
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
Credentials ::MongoCredential{mechanism=null, userName='sampleUser', source='myDb', password=<hidden>, mechanismProperties=<hidden>}

```