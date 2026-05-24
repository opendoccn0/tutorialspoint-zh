# Koa.js - 文件上传

* * *

Web 应用程序需要提供允许文件上传的功能。让我们看看如何从客户端接收文件并将它们存储在我们的服务器上。

我们已经使用 koa-body 中间件来解析请求。该中间件还用于处理文件上传。让我们创建一个表单，允许我们上传文件，然后使用 Koa 保存这些文件。首先创建一个名为**file_upload.pug**的模板，其中包含以下内容。

```
html
   head
      title File uploads
   body
      form(action = "/upload" method = "POST" enctype = "multipart/form-data")
         div
            input(type = "text" name = "name" placeholder = "Name")

         div
            input(type = "file" name = "image")

         div
            input(type = "submit")

```

请注意，您需要在表单中提供与上面相同的编码类型。现在让我们在服务器上处理这些数据。

```
var koa = require('koa');
var router = require('koa-router');
var bodyParser = require('koa-body');
var app = koa();

//Set up Pug
var Pug = require('koa-pug');
var pug = new Pug({
   viewPath: './views',
   basedir: './views',
   app: app 
});

//Set up body parsing middleware
app.use(bodyParser({
   formidable:{uploadDir: './uploads'},    //This is where the files would come
   multipart: true,
   urlencoded: true
}));

var _ = router(); //Instantiate the router

_.get('/files', renderForm);
_.post('/upload', handleForm);

function * renderForm(){
   this.render('file_upload');
}

function *handleForm(){
   console.log("Files: ", this.request.body.files);
   console.log("Fields: ", this.request.body.fields);
   this.body = "Received your data!"; //This is where the parsed request is stored
}

app.use(_.routes()); 
app.listen(3000);

```

当您运行它时，您会得到以下表格。

![文件上传表格](img/108ac4b1cb5d1fa03c9f86be5766671f.png)

当您提交此内容时，您的控制台将产生以下输出。

![文件控制台屏幕](img/7b9300c52e74a7baf41396a2290fe5f9.png)

上传的文件存储在上述输出的路径中。**您可以使用this.request.body.files**访问请求中的文件，并通过**this.request.body.fields**访问该请求中的字段。