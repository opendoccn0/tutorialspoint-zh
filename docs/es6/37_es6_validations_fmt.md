# ES6 - 验证

表单验证通常在客户端输入所有必要的数据然后按下“提交”按钮后在服务器上进行。如果客户端输入的数据不正确或丢失，服务器必须将所有数据发送回客户端并请求使用正确的信息重新提交表单。这确实是一个漫长的过程，给服务器带来了很大的负担。

JavaScript 提供了一种在将表单数据发送到 Web 服务器之前在客户端计算机上验证该数据的方法。表单验证通常执行两个功能。

*   **基本验证**- 首先，必须检查表单以确保填写所有必填字段。只需要循环遍历表单中的每个字段并检查数据。
*   **数据格式验证**- 其次，必须检查输入的数据的形式和值是否正确。您的代码必须包含适当的逻辑来测试数据的正确性。

### 例子

我们将通过一个例子来了解验证的过程。这是一个 html 格式的简单表单。

```html
<html>
   <head> 
      <title>Form Validation</title> 
      <script type = "text/javascript"> 
         <!--  
            // Form validation code will come here.  
            //
         --> 
      </script> 
   </head> 
   <body> 
      <form action = "/cgi-bin/test.cgi" name = "myForm" onsubmit = "return(validate());"> 
         <table cellspacing = "2" cellpadding = "2" border = "1"> 
            <tr> 
               <td align = "right">Name</td> 
               <td><input type = "text" name = "Name" /></td>
            </tr> 
            <tr> 
               <td align = "right">EMail</td> 
               <td><input type = "text" name = "EMail" /></td> 
            </tr> 
            <tr> 
               <td align = "right">Zip Code</td> 
               <td><input type = "text" name = "Zip" /></td> 
            </tr> 
            <tr> 
               <td align = "right">Country</td> 
               <td> 
                  <select name = "Country"> 
                     <option value = "-1" selected>[choose yours]</option> 
                     <option value = "1">USA</option> 
                     <option value = "2">UK</option> 
                     <option value = "3">INDIA</option> 
                  </select> 
               </td> 
            </tr> 
            <tr> 
               <td align = "right"></td> 
               <td><input type = "submit" value = "Submit" /></td> 
            </tr> 
         </table> 
      </form> 
   </body> 
</html>
```

### 输出

成功执行上述代码后将显示以下输出。

![表单验证](img/592f1b5d0826458fdb7d69e790c682c8.png)

## 基本表单验证

首先让我们看看如何进行基本的表单验证。在上面的表单中，我们在`onsubmit`事件发生时调用`validate()`来验证数据。以下代码显示了此`validate()`函数的实现。

```javascript
<script type = "text/javascript"> 
   <!--  
      // Form validation code will come here.
      function validate() {    
         if( document.myForm.Name.value == "" ) {  
            alert( "Please provide your name!" );      
            document.myForm.Name.focus() ;      
            return false;  
         }  
         if( document.myForm.EMail.value == "" ) {  
            alert( "Please provide your Email!" );      
            document.myForm.EMail.focus() ;      
            return false; 
         }  
         if( document.myForm.Zip.value == "" ||            
         isNaN( document.myForm.Zip.value ) ||            
         document.myForm.Zip.value.length != 5 ) {  
            alert( "Please provide a zip in the format #####." );      
            document.myForm.Zip.focus() ;      
            return false;  
         }  
         if( document.myForm.Country.value == "-1" ) {  
            alert( "Please provide your country!" );      
            return false;  
         }  
         return( true );  
      }  
      //
   --> 
</script>
```

## 数据格式验证

现在我们将了解如何在将输入的表单数据提交到 Web 服务器之前对其进行验证。

以下示例显示如何验证输入的电子邮件地址。电子邮件地址必须至少包含一个“@”符号和一个点 (.)。此外，“@”不得是电子邮件地址的第一个字符，最后一个点必须至少是“@”符号之后的一个字符。

### 例子

尝试使用以下代码进行电子邮件验证。

```javascript
<script type = "text/javascript"> 
   <!--  
      function validateEmail() { 
         var emailID = document.myForm.EMail.value;    
         atpos = emailID.indexOf("@");    
         dotpos = emailID.lastIndexOf(".");    

         if (atpos < 1 || ( dotpos - atpos < 2 )) {       
            alert("Please enter correct email ID")         
            document.myForm.EMail.focus() ;         
            return false;    
         }     
         return( true );  
      } 
      //
   --> 
</script>
```