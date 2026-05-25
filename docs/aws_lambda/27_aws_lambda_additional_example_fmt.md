# AWS Lambda – 附加示例

到目前为止，我们已经看到了 AWS Lambda 与 AWS 服务的配合。基于这些知识，让我们创建一个简单的用户注册表单并使用 API 网关将数据发布到 AWS Lambda。AWS Lambda 将从事件或 API 网关触发器获取数据，并将这些详细信息添加到 DynamoDB 表中。

## 例子

让我们考虑一个例子并对其执行以下功能 -

*   创建 DynamoDB 表
*   创建用户注册表格
*   创建 AWS Lambda 和 API 网关以使用 AWS SNS 服务向手机发送消息
*   创建 AWS Lambda 和 API 网关以 POST 表单数据并插入 DynamoDb 表
*   创建 AWS Lambda 和 API 网关以从 Dynamodb 表读取数据
*   用户注册表的最终工作

## 创建 DynamoDB 表

输入的数据将存储在 DynamodDB 表中。我们将使用 API 网关共享通过 AWS Lambda 输入的数据，稍后 AWS Lambda 将在 DynamoDB 中添加详细信息。

您可以使用以下详细信息在 AWS 控制台中创建 DynamodDB 表。首先，转到 AWS 服务并单击`DynamoDB`。单击`表`创建表，如下所示 -

![创建 DynamoDB 表](img/9f0b27894c54234e2b3fd2694d642342.png)

![表数据](img/d5b67dc6f006f818c3112187be87f8da.png)

您可以使用 ARN 为 DynamoDB 创建与 AWS Lambda 一起使用的策略。

转到 IAM 并选择`策略`。单击`创建策略`，选择服务作为 DynamodDB，如下所示 -

![选择政策](img/f3ea2382bca4697b3552a83bcc80ce52.png)

单击`所有 DynamoDB`操作，如上所示。选择资源并输入表的 ARN，如下所示 -

![所有 DynamoDB](img/a7f4a0728a9dc0534fcd23d38dbd2d77.png)

现在，单击`“添加”`，如下所示。

![单击添加](img/3806c007b6d9dc2a510fb77aaa6418d8.png)

如果单击屏幕末尾的`“查看策略”按钮，您可以看到以下窗口 -`

![审查政策](img/d41c0ca0e71cc220b620ead59ffed408.png)

输入策略名称，然后单击页面末尾的`“创建策略”按钮。`现在，我们需要创建与 Lambda 一起使用的角色。我们需要 DynamoDB、APIGateway 和 Lambda 的权限。

转到 AWS 服务并选择 IAM。从左侧选择角色并添加所需的角色。

![创建策略按钮](img/a837d69cb1a57371f11315747e35eb7f.png)

输入角色名称并单击`创建角色`。创建的角色是`roleforlambdaexample`。

## 创建用户注册表格

这是用户注册表单的显示，用于输入 dynamodb 表并读取数据。

![用户注册](img/03797bac6629f747b8e53e227568dbca.png)

## 创建 AWS Lambda 和 API Gateway 以使用 SNS 服务将 OTP 消息发送到手机

如果您看到用户注册表单，有一个按钮`验证电话`。假设用户输入电话号码并单击`“验证电话”`按钮以验证电话号码。

为此目的 -

当用户单击此按钮时，将调用包含电话详细信息的 API 网关 post 方法，并在内部触发 AWS Lambda。

然后，AWS Lambda 将OTP 发送到使用AWS SNS 服务输入的电话号码。

用户收到 OTP 并必须输入此 OTP 号码。

输入电话号码并单击`“验证电话”按钮后，将出现输入 OTP 的文本框。`

从 AWS Lambda 收到的 OTP 和用户输入的 OTP 必须匹配，才能允许用户提交用户注册表单。

这里显示了一个解释电话验证工作原理的简单框图 -

![社交网络服务](img/21128bc26b62da07dc75df1802132d22.png)

创建的 AWS Lambda 函数如下所示 -

![已创建 Lambda 函数](img/561a7b52d729ee5019e3908159bc6944.png)

相应的AWS Lambda代码如下：

```javascript
const aws =  require("aws-sdk");
const sns = new aws.SNS({
   region:'us-east-1'
});
exports.handler = function(event, context, callback) {
   let phoneno = event.mphone;
   let otp = Math.floor(100000 + Math.random() * 900000);
   let snsmessage = "Your otp is : "+otp;
   sns.publish({
      Message: snsmessage,
      PhoneNumber: "+91"+phoneno
   }, function (err, data) {
      if (err) {
         console.log(err);
         callback(err, null);
      } else {
         console.log(data);
         callback(null, otp);
      }	
   });
};
```

请注意，我们使用 SNS 服务发送 OTP 代码。该代码用于验证用户在用户注册表中输入的手机号码。为上述电话验证创建的 API 网关如下 -

![默认超时](img/24dd5e423e524f68fd4c8f38c94fd39b.png)

![应用程序Json](img/369365e8da3ba93674b7012d3f2b80de.png)

给出的 Lambda 函数是`phonevalidationexample`。我们在此处获取手机详细信息以在 AWS Lambda 中使用。然后，AWS Lambda 会将 OTP 代码发送到给定的手机号码。

## 创建 AWS Lambda 和 API Gateway 以 POST 表单数据并插入 DynamoDB 表

对于用户注册表，所有字段都是必填字段。进行 AJAX 调用，其中在表单中输入的数据将发布到 API 网关 URL。

这里显示了一个简单的框图，解释了提交按钮的工作原理 -

![框图 Dynamodb 表](img/c9867bce8b320254b1f8eeee530ee70f.png)

填写表单后，提交按钮将调用 API 网关，从而触发 AWS Lambda。AWS Lambda 将从事件或 API 网关获取表单的详细信息，并将数据插入到 DynamodDB 表中。

让我们了解 API Gateway 和 AWS Lambda 的创建。

首先，转到 AWS 服务并单击 Lambda。创建的 Lambda 函数如下所示 -

![拉姆达示例](img/2d114b09783c05472d6411eabe4ccb5f.png)

现在，要创建 API 网关，请转到 AWS 服务并选择`API Gateway`。单击如下所示的`创建 API`按钮。

![创建API](img/ba08a176391cee4125fe2f0e77c1c983.png)

输入`API 名称`，然后单击`创建 API`按钮以添加 API。

![创建API按钮](img/817de6b07b93ddbad87542eb4944851c.png)

现在，创建了一个名为`registeruser`的 API 。选择 API 并单击`Actions`下拉列表以创建`Resource`。

![新子资源](img/f258ab89b124e2327fc89fac1b7a3ccb.png)

单击`创建资源`。现在，让我们添加`POST`方法。为此，单击左侧创建的资源，然后从`操作`下拉列表中选择`创建方法`。这将显示下拉菜单，如下所示 -

![创建方法](img/2827be0134cd495c0e3f82ee73246755.png)

选择 POST 方法并添加我们上面创建的 Lambda 函数。

![后期设置](img/9e25ba0cde62522038c91bf0d9ff0cdd.png)

单击`保存`按钮添加方法。要将表单详细信息发送到 Lambda 函数`lambdaexample，`我们需要添加`集成请求`，如下所示 -

![整合请求](img/08dfbd66d16aa279c6ed161f86c1c7f1.png)

要发布表单详细信息，您必须单击`“集成请求”`。它将显示以下详细信息。

![添加用户帖子](img/a8322640380b6cf9f7707c99006de0d6.png)

单击`正文映射模板`以添加要发布的表单字段。

![正文模板](img/32ab8fff20cddbf7e3dcc507d561a6d5.png)

接下来，单击`添加映射模板`并输入内容类型。在这里，我们添加了`application/json`作为内容类型。单击它，在这里您需要输入 json 格式的字段，如下所示 -

![添加映射模板](img/07c8fe279c206dd4edcf507a813cb274.png)

现在，单击`“保存”`按钮并部署 API，如下所示 -

![部署保存按钮](img/e6c75493cf2a7040f6cdd22f9b34d622.png)

这是为 POST 创建的 API，它将在我们的 .html 文件中使用。请注意，我们需要为创建的资源启用 CORS。将使用 api 网关 url 进行 ajax 调用，因此必须启用 CORS。

选择要启用 CORS 的方法。单击`“启用 CORS”并替换现有的 CORS 标头`。

![核心头](img/9f7ec0e67aff1edd735a93d2a529a727.png)

它显示确认屏幕如下 -

![确认画面](img/625fd2578aeee9f4b97979a507f32c5d.png)

单击`是，替换现有值`以启用 CORS。

![是 已更换](img/0d2230a2e85afb7bb3e40fb73ecc78c4.png)

POST API 网关的 AWS Lambda 代码如下所示 -

```javascript
const aws =  require("aws-sdk");
const docClient = new aws.DynamoDB.DocumentClient({
   region:'us-east-1'
});
exports.handler = function(event, context, callback) {
   console.log(event);
   console.log("Entering Data");
   var data = {
      TableName : "registeruser",
      Item : {
         first_name:event.fname,
         last_name:event.lname,
         emailid:event.emailid,	  
         mobile_no : event.mphone,
         otp:event.otp,
         username:event.uname,
         password:event.passwd,
         confirm_password:event.cpasswd
      }
   }
   docClient.put(data, function(err, value) {
      if (err) {
         console.log("Error");
         callback(err, null);
      } else {
         console.log("data added successfully");
         callback(null, value);
      }
   });
}
```

AWS Lambda 处理程序中的事件参数将包含之前在 POST 集成请求中添加的所有详细信息。事件的详细信息将添加到 DynamodDB 表中，如代码所示。

现在，我们需要从 AWS-SDK 获取服务详细信息，如下所示 -

```javascript
const aws =  require("aws-sdk");
const docClient = new aws.DynamoDB.DocumentClient({
   region:'us-east-1'
});
var data = {
   TableName : "registeruser",
   Item : {
      first_name:event.fname,
      last_name:event.lname,	
      emailid:event.emailid,
      mobile_no : event.mphone,
      otp:event.otp,
      username:event.uname,
      password:event.passwd,
      confirm_password:event.cpasswd
   }
}
docClient.put(data, function(err, value) {
   if (err) {
		console.log("Error");
      callback(err, null);
   } else {
      console.log("data added successfully");
      callback(null, value);
   }
});
```

## 创建 AWS Lambda 和 API Gateway 以从 DynamodDB 表读取数据

现在，我们将创建 AWS Lambda 函数来从 DynamoDB 表读取数据。我们将触发 AWS Lambda 函数的 APIGateway，该函数将数据发送到 html 表单。

创建的 AWS Lambda 函数如下所示 -

![读取数据](img/c57c78b33cab2320a092153bd4dc0f13.png)

相应的AWS Lambda代码如下 -

```javascript
const aws =  require("aws-sdk");
const docClient = new aws.DynamoDB.DocumentClient({
   region:'us-east-1'
});
exports.handler = function(event, context, callback) {
   var readdata = {
      TableName : "registeruser",
      Limit : 10
   }
   docClient.scan(readdata, function(err, data) {
      if (err) {
         console.log("Error");
         callback(err, null);
      } else {
         console.log("Data is " + data);
         callback(null, data);
      }
   });
}
```

此处从 DynamoDB 表读取数据并将其提供给回调。现在，我们将创建 APIGateway 并添加 AWS Lambda 函数作为触发器。

我们将在之前创建的 API 中添加 get 方法。

![API已创建](img/d11d395e67d9c9d80d910ad1754b1877.png)

添加的 Lambda 函数是`lambdareaddataexample`。单击`“保存”`以保存方法并部署 api。

## 用户注册表的最终工作

表格的最终显示如下所示 -

![最后的工作](img/4594b7dca408a986983370723395bb53.png)

现在，输入如上所示的详细信息。请注意，提交按钮被禁用。仅当输入所有详细信息后才会启用它 -

![输入详细信息](img/e49139136ad02392901e2d3a20f1e302.png)

现在，输入手机号码并单击`验证电话`按钮。它将显示警报消息`“OTP 已发送到手机，请输入 OTP 继续”`。发送到手机号码的 OTP 如下 -

![奥特普](img/79bd9cf628d979d6bdc5ade2234540ab.png)

输入 OTP 和其余详细信息并提交表格。

![其余细节](img/8c1c94aadf4f8eb4d5385ac6174e37a5.png)

提交后 `DynamoDB` `registeruser` 表中的数据如下所示 -

![注册用户](img/7d426b2bd9779a317a7e967924e0d302.png)

代码详细信息如下 -

`示例1.html`

```html
<html>
   <head>
      <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.3.1/jquery.min.js"></script>
      <script type="text/javascript" src="formdet.js"></script>
      <style>
         input[type=text], input[type=password],button {
            width: 100%;
            padding: 5px 5px;
            margin: 5px 0;
            box-sizing: border-box;
         }
         #maincontainer {
            width: 80%;
            margin: auto;
            padding: 10px;
         }
         div#userregistration {
            width: 60%;
            float: left;
         }
         div#userdisplay {
            margin-left: 60%;   
         }
      </style>
   </head>

<body>
      <div id="maincontainer">
         <div id="userregistration">
            <h1>User Registration Form</h1>
            <table border="0">
               <tr>
                  <td><b>First Name<span style="color:red;">*</span> : </b></td>
                  <td><input type="text" value="" name="fname" id="fname" /></td>
                  <td id="tdfname" style="display:none;"><span style="color:red;">Enter First Name</span></td>
               </tr>
               <tr>
                  <td><b>Last Name<span style="color:red;">*</span> : </b></td>
                  <td><input type="text" value="" name="lname" id="lname" /></td>
                  <td id="tdlname" style="display:none;"><span style="color:red;">Enter Last Name</span></td>
               </tr>
               <tr>
                  <td><b>Email Id<span style="color:red;">*</span> : </b></td>
                  <td><input type="text" value="" name="emailid" id="emailid" /></td>
                  <td id="tdemailid" style="display:none;"><span style="color:red;">Enter Email</span></td>
               </tr>
               <tr>
                  <td><b>Mobile No<span style="color:red;">*</span> : </b></td>
                  <td><input type="text" name="mphone" id="mphone"/></td>
                  <td id="tdmphone" style="display:none;"><span style="color:red;">Enter Mobile Number</span></td>
               </tr>   
               <tr>
                  <td></td>
                  <td><button id="validatephone">validate phone</button></td>	 
                  <td></td>
               </tr>
               <tr id="otpdiv" style="display:none;">
                  <td><b>Enter OTP<span style="color:red;">*</span>:</b></td>
                  <td><input type="text" value="" name="otp" id="otp" /></td>
                  <td id="tdotp" style="display:none;"><span style="color:red;">Enter OTP</span></td>
               </tr>
               <tr>
                  <td><b>Username<span style="color:red;">*</span>: </b></td>
                  <td><input type="text" value="" name="uname" id="uname"/></td>
                  <td id="tduname" style="display:none;"><span style="color:red;">Enter Username</span></td>
               </tr>
                  <tr><td><b>Password<span style="color:red;">*</span> :</b></td>
                  <td><input type="password" value="" name="passwd" id="passwd"/></td>
                  <td id="tdpasswd" style="display:none;"><span style="color:red;">Enter Password</span></td>
               </tr>
                  <tr><td><b>Confirm Password<span style="color:red;">*</span> :</b></td>
                  <td><input type="password" value="" name="cpasswd" id="cpasswd"/></td>
                  <td id="tdcpasswd" style="display:none;"><span style="color:red;">Enter Confirm Password</span></td>
               </tr>
               <tr>
                  <td></td>
                  <td><button name="submit" id="submit" style="display:;" disabled="true">Submit</button></td>
                  <td></td>
               </tr>
            </table>
         </div>

<div id="userdisplay">
            <h1>User Display</h1>
            <table id="displaydetails" style="display:block;width:80%;padding:5px;margin:5px; border: 1px solid black;">
               <tr>
                  <td></td>
                  <td>FirstName</td>
                  <td>LastName</td>
                  <td>Mobile No</td>
                  <td>EmailID</td>
               </tr>
            </table>
         </div>
      </div>
   </body>
</html>
```

`表单det.js`

# 用户注册与数据管理功能实现

## 表单验证函数

`validateform()` 函数用于验证表单字段。它检查 `$("#fname")`、`$("#lname")`、`$("#emailid")`、`$("#mphone")`、`$("#otp")`、`$("#uname")`、`$("#passwd")` 和 `$("#cpasswd")` 的值是否为空。如果任何字段为空，则显示对应的错误提示元素（如 `$("#tdfname")`）并递增 `sError` 变量。最后，如果 `sError` 为空字符串，则返回 `true`；否则返回 `false`。

```javascript
function validateform() {
   var sError="";
   if ($("#fname").val() === "") {
      $("#tdfname").css("display","");
      sError++;
   }
   if ($("#lname").val() === "") {
      $("#tdlname").css("display","");
      sError++;
   }
   if ($("#emailid").val() === "") {
      $("#tdemailid").css("display","");
      sError++;
   }
   if ($("#mphone").val() === "") {
      $("#tdmphone").css("display","");
      sError++;
   }
   if ($("#otp").val() === "") {
      $("#tdotp").css("display","");
      sError++;
   }
   if ($("#uname").val() === "") {
      $("#tduname").css("display","");
      sError++;
   }
   if ($("#passwd").val() === "") {
      $("#tdpasswd").css("display","");
      sError++;
   }
   if ($("#cpasswd").val() === "") {
      $("#tdcpasswd").css("display","");
      sError++;
   }
   if (sError === "") {
      return true;
   } else {
      return false;
   }
}
```

## 字段变化事件处理

以下代码为各个输入字段添加了 `change` 事件处理程序。当字段值不为空时，隐藏对应的错误提示元素（例如 `$("#tdfname")`）；当字段值为空时，则显示错误提示。

```javascript
$("#fname").change(function() {
   if ($("#fname").val() !== "") {
      $("#tdfname").css("display","none");			
   } else {
      $("#tdfname").css("display","");			
   }
});
$("#lname").change(function() {
   if ($("#lname").val() !== "") {
      $("#tdlname").css("display","none");			
   } else {
      $("#tdlname").css("display","");			
   }
});
$("#emailid").change(function() {
   if ($("#emailid").val() !== "") {
      $("#tdemailid").css("display","none");			
   } else {
      $("#tdemailid").css("display","");			
   }
});
$("#mphone").change(function() {
   if ($("#mphone").val() !== "") {
      $("#tdmphone").css("display","none");			
   } else {
      $("#tdmphone").css("display","");			
   }
});
$("#otp").change(function() {
   if ($("#otp").val() !== "") {
      $("#tdotp").css("display","none");			
   } else {
      $("#tdotp").css("display","");			
   }
});
$("#uname").change(function() {
   if ($("#uname").val() !== "") {
      $("#tduname").css("display","none");			
   } else {
      $("#tduname").css("display","");			
   }
});
$("#passwd").change(function() {
   if ($("#passwd").val() !== "") {
      $("#tdpasswd").css("display","none");			
   } else {
      $("#tdpasswd").css("display","");			
   }
});
$("#cpasswd").change(function() {
   if ($("#cpasswd").val() !== "") {
      $("#tdcpasswd").css("display","none");			
   } else {
      $("#tdcpasswd").css("display","");			
   }
});
```

## 数据获取与展示

`getdata()` 函数通过 AJAX GET 请求从 `posturl` 获取用户数据。成功获取后，它清空 `$("#displaydetails")` 元素，设置其显示样式，并构建一个包含表头（Name, Mobile No, EmailID）的表格行。然后遍历返回的 `data.Items`，为每个 `registeruser` 对象创建一行表格数据，背景色根据索引 `a` 交替变化。

```javascript
var posturl = "https://4rvwimysc1.execute-api.us-east-1.amazonaws.com/prod/adduser";
var phonevalidationurl = "https://wnvt01y6nc.execute-api.us-east-1.amazonaws.com/prod/validate";
var otpsend = "";
function getdata() {
   var a = 0;
   $.ajax({
      type:'GET',
      url:posturl,				
      success: function(data) {
         $("#displaydetails").html('');
         $("#displaydetails").css("display", "");
         console.log(data);
         $("#displaydetails").append('<tr style="padding:5px;margin:5px;background-color:gray;"><td>Name</td><td>Mobile No</td><td>EmailID</td></tr>');
         data.Items.forEach(function(registeruser) {
            var clr = (a%2 === 0) ? "#eee": "white";
            a++;
            $("#displaydetails").append('<tr style="padding:5px;margin:5px;background-color:'+clr+'"><td>'+registeruser.first_name+'-'+registeruser.last_name+'</td><td>'+registeruser.mobile_no+'</td><td>'+registeruser.emailid+'</td></tr>');
         });
      },
      error: function(err) {
         console.log(err);
      }
   });
}
```

## 页面初始化与事件绑定

在 `$(document).ready()` 中，绑定了多个事件处理程序。`$("#otp")` 的 `change` 事件用于验证输入的 OTP (`otpentered`) 是否与发送的 OTP (`otpsend`) 匹配，从而启用或禁用提交按钮。`$("#validatephone")` 的 `click` 事件触发手机号验证流程。`$("#submit")` 的 `click` 事件在表单验证通过后，通过 AJAX POST 请求将用户数据提交到 `posturl`。最后，调用 `getdata()` 初始加载数据。

```javascript
$(document).ready(function() {
   $("#otp").on("change", function() {
      var otpentered = $("#otp").val();
      if (otpsend == otpentered) {
         document.getElementById("submit").disabled = false;
      } else {
         alert("OTP is not valid.Please enter the valid one or validate phone again to continue!");
         document.getElementById("submit").disabled = true;
      }
   });
   $("#validatephone").on("click", function() {
      $.ajax({
         type:'POST',
         url:phonevalidationurl,
         data:JSON.stringify({
            "mphone":$("#mphone").val()					
         }),
         success: function(data) {
            $("#otpdiv").css("display", "");
            alert("OTP is send to the mobile, please enter to continue");
            console.log(data);
            otpsend = data;
         },
         error : function(err) {
            $("#otpdiv").css("display", "none");
            alert("Invalid mobile no.");
         }
      });
   });
   $("#submit").on("click", function() {
      if (validateform()) {
         $.ajax({
            type:'POST',
            url:posturl,
            data:JSON.stringify({
               "fname": $("#fname").val(),
               "lname": $("#lname").val(),
               "emailid":$("#emailid").val(),
               "mphone":$("#mphone").val(),
               "otp":$("#otp").val(),
               "uname":$("#uname").val(),
               "passwd":$("#passwd").val(),
               "cpasswd":$("#cpasswd").val()
            }),
            success: function(data) {
               alert("Data added successfully");
               console.log(data);
               getdata();
            }
         });
      }
   });
   getdata();
});
```

到目前为止，我们已经对创建的 API 进行了 AJAX 调用并发布了数据，如上所示。

## 提交用户数据

将数据添加到表的 AJAX 调用如下：

```javascript
var posturl = "https://4rvwimysc1.execute-api.us-east-1.amazonaws.com/prod/adduser";
$(document).ready(function() {
   $("#submit").on("click", function() {
      if (validateform()) {
         $.ajax({
            type:'POST',
            url:posturl,
            data:JSON.stringify({
               "fname": $("#fname").val(),
               "lname": $("#lname").val(),
               "emailid":$("#emailid").val(),
               "mphone":$("#mphone").val(),
               "otp":$("#otp").val(),
               "uname":$("#uname").val(),
               "passwd":$("#passwd").val(),
               "cpasswd":$("#cpasswd").val()
            }),
            success: function(data) {
               alert("Data added successfully");
               console.log(data);
               getdata();
            }
         });
      }
   });
});
```

## 读取并展示数据

请注意，要读取数据，需要调用 `getdata()` 函数，其代码如下：

```javascript
function getdata() {
   var a = 0;
   $.ajax({
      type:'GET',
      url:posturl,				
      success: function(data) {
         $("#displaydetails").html('');
         $("#displaydetails").css("display", "");
         console.log(data);
         $("#displaydetails").append('<tr style="padding:5px;margin:5px;background-color:gray;"><td>Name</td><td>Mobile No</td><td>EmailID</td></tr>');
         data.Items.forEach(function(registeruser) {
            var clr = (a%2 === 0) ? "#eee": "white";
            a++;
            $("#displaydetails").append('<tr style="padding:5px;margin:5px;background-color:'+clr+'"><td>'+registeruser.first_name+'-'+registeruser.last_name+'</td><td>'+registeruser.mobile_no+'</td><td>'+registeruser.emailid+'</td></tr>');
         });
      },
      error: function(err) {
         console.log(err);
      }
   });
}
```

## 手机号验证与OTP处理

当您单击手机号码验证按钮 (`$("#validatephone")`) 时，将调用以下代码并向 `phonevalidationurl` 发送手机号码。成功发送后，显示 OTP 输入区域 (`$("#otpdiv")`) 并将返回的 OTP 值存储在 `otpsend` 变量中。

```javascript
var phonevalidationurl = "https://wnvt01y6nc.execute-api.us-east-1.amazonaws.com/prod/validate";
var otpsend = "";
$("#validatephone").on("click", function() {
   $.ajax({
      type:'POST',
      url:phonevalidationurl,
      data:JSON.stringify({
         "mphone":$("#mphone").val()					
      }),
      success: function(data) {
         $("#otpdiv").css("display", "");
         alert("OTP is send to the mobile, please enter the OTP to continue");
         console.log(data);
         otpsend = data;
      },
      error : function(err) {
         $("#otpdiv").css("display", "none");
         alert("Invalid mobile no.");
      }
   });
});

// Validate otp
$("#otp").on("change", function() {
   var otpentered = $("#otp").val();
   if (otpsend == otpentered) {
      document.getElementById("submit").disabled = false;
   } else {
      alert("OTP is not valid.Please enter the valid one or validate phone again to continue!");
      document.getElementById("submit").disabled = true;
   }
}
```