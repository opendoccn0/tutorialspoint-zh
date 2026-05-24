# Apache HttpClient - 用户身份验证

* * *

使用HttpClient，您可以连接到需要用户名和密码的网站。本章说明如何对要求用户名和密码的站点执行客户端请求。

## 第 1 步 - 创建 CredentialsProvider 对象

CredentialsProvider接口维护一个集合**来**保存用户登录凭据。**您可以通过实例化BasicCredentialsProvider**类（该接口的默认实现）来创建其对象。

```
CredentialsProvider credentialsPovider = new BasicCredentialsProvider();

```

## 第 2 步 - 设置凭据

**您可以使用setCredentials()**方法将所需的凭据设置到 CredentialsProvider 对象。

该方法接受两个对象，如下所示 -

*   **AuthScope 对象**- 指定详细信息（如主机名、端口号和身份验证方案名称）的身份验证范围。

*   **凭据对象**- 指定凭据（用户名、密码）。

**使用主机和代理的setCredentials()**方法设置凭据，如下所示 -

```
credsProvider.setCredentials(new AuthScope("example.com", 80), 
   new UsernamePasswordCredentials("user", "mypass"));
credsProvider.setCredentials(new AuthScope("localhost", 8000), 
   new UsernamePasswordCredentials("abc", "passwd"));

```

## 第 3 步 - 创建 HttpClientBuilder 对象

使用**HttpClients类的****custom()**方法创建**HttpClientBuilder**。

 ****```
//Creating the HttpClientBuilder
HttpClientBuilder clientbuilder = HttpClients.custom();

```

## 第 4 步 - 设置凭证Povider

**您可以使用setDefaultCredentialsProvider()**方法将上面创建的凭据Povider 对象设置为 HttpClientBuilder 。

通过将上一步中创建的 CredentialProvider 对象传递给**CredentialsProvider object()**方法，将其设置为客户端构建器，如下所示。

```
clientbuilder = clientbuilder.setDefaultCredentialsProvider(credsProvider);

```

## 第 5 步 - 构建 CloseableHttpClient

使用**HttpClientBuilder类的****build()**方法构建**CloseableHttpClient**对象。

 ****```
CloseableHttpClient httpclient = clientbuilder.build()

```

## 第 6 步 - 创建 HttpGet 对象并执行它

通过实例化 HttpGet 类来创建 HttpRequest 对象。**使用execute()**方法执行此请求。

```
//Creating a HttpGet object
HttpGet httpget = new HttpGet("https://www.tutorialspoint.com/ ");

//Executing the Get request
HttpResponse httpresponse = httpclient.execute(httpget);

```

## 例子

以下是一个示例程序，演示了如何对需要用户身份验证的目标站点执行 HTTP 请求。

```
import org.apache.http.Header;
import org.apache.http.HttpResponse;
import org.apache.http.auth.AuthScope;
import org.apache.http.auth.Credentials;
import org.apache.http.auth.UsernamePasswordCredentials;
import org.apache.http.client.CredentialsProvider;
import org.apache.http.client.methods.HttpGet;
import org.apache.http.impl.client.BasicCredentialsProvider;
import org.apache.http.impl.client.CloseableHttpClient;
import org.apache.http.impl.client.HttpClientBuilder;
import org.apache.http.impl.client.HttpClients;

public class UserAuthenticationExample {

   public static void main(String args[]) throws Exception{

      //Create an object of credentialsProvider
      CredentialsProvider credentialsPovider = new BasicCredentialsProvider();

      //Set the credentials
      AuthScope scope = new AuthScope("https://www.tutorialspoint.com/questions/", 80);

      Credentials credentials = new UsernamePasswordCredentials("USERNAME", "PASSWORD");
      credentialsPovider.setCredentials(scope,credentials);

      //Creating the HttpClientBuilder
      HttpClientBuilder clientbuilder = HttpClients.custom();

      //Setting the credentials
      clientbuilder = clientbuilder.setDefaultCredentialsProvider(credentialsPovider);

      //Building the CloseableHttpClient object
      CloseableHttpClient httpclient = clientbuilder.build();

      //Creating a HttpGet object
      HttpGet httpget = new HttpGet("https://www.tutorialspoint.com/questions/index.php");

      //Printing the method used
      System.out.println(httpget.getMethod()); 

      //Executing the Get request
      HttpResponse httpresponse = httpclient.execute(httpget);

      //Printing the status line
      System.out.println(httpresponse.getStatusLine());
      int statusCode = httpresponse.getStatusLine().getStatusCode();
      System.out.println(statusCode);

      Header[] headers= httpresponse.getAllHeaders();
      for (int i = 0; i<headers.length;i++) {
         System.out.println(headers[i].getName());
      }
   }
}

```

## 输出

执行时，上述程序会生成以下输出。

```
GET
HTTP/1.1 200 OK
200

```********