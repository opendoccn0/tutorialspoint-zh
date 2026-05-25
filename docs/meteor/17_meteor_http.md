# 流星 - HTTP

* * *

**该包提供了带有get、post、put**和**delete**方法的 HTTP 请求 API 。

## 安装包

我们将通过在命令提示符窗口中运行以下代码来安装此软件包。

```
C:\Users\username\Desktop\meteorApp>meteor add http

```

## 调用方法

这是通用方法，可以使用**GET**、**POST**、**PUT**和**DELETE**参数。以下示例演示了如何使用**GET**参数。本章中的示例将使用来自[该网站](https://jsonplaceholder.typicode.com/)的假 REST API 。

您可以看到该方法使用四个参数。我们已经提到了第一个参数**GET**。第二个是 API URL。第三个参数是一个空对象，我们可以在其中设置一些可选参数。最后一个方法是异步回调，我们可以在其中处理错误并处理响应。

```
HTTP.call( 'GET', 'http://jsonplaceholder.typicode.com/posts/1', {},
   function( error, response ) {

   if (error) {
      console.log(error);
   } else {
      console.log(response);
   }
});

```

## 获取方法

**可以使用GET**而不是**CALL**方法发送相同的请求。您可以看到现在第一个参数是 API URL。

```
HTTP.get('http://jsonplaceholder.typicode.com/posts/1', {}, function( error, response ) {

   if ( error ) {
      console.log( error );
   } else {
      console.log( response );
   }
});

```

前面的两个示例将记录相同的输出。

![Meteor HTTP 调用](img/93b2ca212556f02ae79642b2ada6b813.png)

## 邮寄方式

在此方法中，我们将需要发送到服务器的数据（**postData**）设置为第二个参数。**其他一切与我们的GET**请求中的相同。

```
var postData = {

   data: {
      "name1": "Value1",
      "name2": "Value2",
   }
}

HTTP.post( 'http://jsonplaceholder.typicode.com/posts', postData, 
   function( error, response ) {

   if ( error ) {
      console.log( error );
   } else {
      console.log( response);
   }
});

```

控制台将记录我们的**postData**对象。

![流星 HTTP 发布](img/94215dfc7d6ede4bb95c2ac455c67c5a.png)

## 放置方法

**我们可以使用PUT**方法更新数据。这个概念与我们上一个例子中的相同。

```
var updateData = {

   data: {
      "updatedName1": "updatedValue1",
      "UpdatedName2": "updatedValue2",
   }
}

HTTP.put( 'http://jsonplaceholder.typicode.com/posts/1', updateData, 
   function( error, response ) {

   if ( error ) {
      console.log( error );
   } else {
      console.log( response );
   }
});

```

现在，我们可以在控制台中看到更新后的对象。

![Meteor HTTP 放置](img/08969ecce39ef7807cc673deb20b2a93.png)

## 删除法

**我们可以使用DEL**方法向服务器发送删除请求。我们将删除**数据**对象内的所有内容。

```
var deleteData = {
   data: {}
}

HTTP.del( 'http://jsonplaceholder.typicode.com/posts/1', deleteData, 
   function( error, response ) {

   if ( error ) {
      console.log( error );
   } else {
      console.log( response );
   }
});

```

控制台将显示删除过程成功。

![Meteor HTTP 德尔](img/8600df0e95b35a0c8bb9e955dab43a6d.png)