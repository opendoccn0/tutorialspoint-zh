# JavaScript 和 Cookie

## 什么是 Cookie？

Web 浏览器和服务器使用 HTTP 协议进行通信，HTTP 是无状态协议。但对于商业网站来说，需要维护不同页面之间的会话信息。例如，一个用户注册在完成许多页面后结束。但如何在所有网页上维护用户的会话信息。

在许多情况下，使用 cookie 是记住和跟踪偏好、购买、佣金以及更好的访问者体验或网站统计所需的其他信息的最有效方法。

## 怎么运行的？

您的服务器以 cookie 的形式向访问者的浏览器发送一些数据。浏览器可以接受 cookie。如果存在，它将作为纯文本记录存储在访问者的硬盘上。现在，当访问者到达站点上的另一个页面时，浏览器会将相同的 cookie 发送到服务器以供检索。一旦检索到，您的服务器就会知道/记住之前存储的内容。

Cookie 是 5 个可变长度字段的纯文本数据记录：

*   **过期** - cookie 过期的日期。如果此项为空，则当访问者退出浏览器时，cookie 将过期。
*   **域** - 您网站的域名。
*   **Path** - 设置 cookie 的目录或网页的路径。如果您想从任何目录或页面检索 cookie，则该字段可能为空。
*   **安全** - 如果此字段包含单词“安全”，则只能通过安全服务器检索 cookie。如果此字段为空，则不存在此类限制。
*   **Name=Value** - Cookie 以键值对的形式设置和检索。

Cookie 最初是为 CGI 编程而设计的。Cookie 中包含的数据会在 Web 浏览器和 Web 服务器之间自动传输，因此服务器上的 CGI 脚本可以读取和写入存储在客户端上的 Cookie 值。

JavaScript 还可以使用 `Document` 对象的 `cookie` 属性来操作 cookie。JavaScript 可以读取、创建、修改和删除适用于当前网页的 cookie。

### 存储 Cookie

创建 cookie 最简单的方法是将字符串值分配给 `document.cookie` 对象，如下所示。

```javascript
document.cookie = "key1 = value1;key2 = value2;expires = date";
```

这里的 `expires` 属性是可选的。如果您为此属性提供有效的日期或时间，则 cookie 将在给定日期或时间到期，此后将无法访问 cookie 的值。

**注意** - Cookie 值可能不包含分号、逗号或空格。因此，您可能需要使用 JavaScript `escape()` 函数对值进行编码，然后再将其存储到 cookie 中。如果这样做，则在读取 cookie 值时还必须使用相应的 `unescape()` 函数。

#### 例子

尝试以下操作。它在输入 cookie 中设置客户名称。

[现场演示](http://tpcg.io/NhTewF)

```html
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function WriteCookie() {
               if( document.myform.customer.value == "" ) {
                  alert("Enter some value!");
                  return;
               }
               cookievalue = escape(document.myform.customer.value) + ";";
               document.cookie = "name=" + cookievalue;
               document.write ("Setting Cookies : " + "name=" + cookievalue );
            }
         //-->
      </script>      
   </head>

   <body>      
      <form name = "myform" action = "">
         Enter name: <input type = "text" name = "customer"/>
         <input type = "button" value = "Set Cookie" onclick = "WriteCookie();"/>
      </form>   
   </body>
</html>
```

#### 输出

[/javascript/src/write_cookie.htm](/javascript/src/write_cookie.htm)

现在你的机器有一个名为 `name` 的 cookie。您可以使用多个以逗号分隔的键=值对来设置多个 cookie。

## 读取 Cookie

读取 cookie 与写入 cookie 一样简单，因为 `document.cookie` 对象的值就是 cookie。因此，只要您想访问 cookie，就可以使用该字符串。`document.cookie` 字符串将保留以分号分隔的名称=值对的列表，其中 `名称` 是 cookie 的名称，值是其字符串值。

您可以使用字符串的 `split()` 函数将字符串分解为键和值，如下所示。

#### 例子

尝试以下示例来获取所有 cookie。

[现场演示](http://tpcg.io/3jrgga)

```html
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function ReadCookie() {
               var allcookies = document.cookie;
               document.write ("All Cookies : " + allcookies );

               // Get all the cookies pairs in an array
               cookiearray = allcookies.split(';');

               // Now take key value pair out of this array
               for(var i=0; i<cookiearray.length; i++) {
                  name = cookiearray[i].split('=')[0];
                  value = cookiearray[i].split('=')[1];
                  document.write ("Key is : " + name + " and Value is : " + value);
               }
            }
         //-->
      </script>      
   </head>

   <body>     
      <form name = "myform" action = "">
         <p> click the following button and see the result:</p>
         <input type = "button" value = "Get Cookie" onclick = "ReadCookie()"/>
      </form>      
   </body>
</html>
```

**注意** - 这里的 `length` 是 `Array` 类的一个方法，它返回数组的长度。我们将在单独的章节中讨论数组。到时候，请试着消化一下。

[/javascript/src/reading_cookies.htm](/javascript/src/reading_cookies.htm)

**注意** - 您的机器上可能已经设置了一些其他 cookie。上面的代码将显示您机器上设置的所有 cookie。

## 设置 Cookie 到期日期

您可以通过设置到期日期并将到期日期保存在 cookie 中，将 cookie 的生命周期延长到当前浏览器会话之后。这可以通过将 `expires` 属性设置为日期和时间来完成。

#### 例子

尝试以下示例。它说明了如何将 cookie 的有效期延长 1 个月。

[现场演示](http://tpcg.io/pPp4ZY)

```html
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function WriteCookie() {
               var now = new Date();
               now.setMonth( now.getMonth() + 1 );
               cookievalue = escape(document.myform.customer.value) + ";"

               document.cookie = "name=" + cookievalue;
               document.cookie = "expires=" + now.toUTCString() + ";"
               document.write ("Setting Cookies : " + "name=" + cookievalue );
            }
         //-->
      </script>      
   </head>

   <body>
      <form name = "myform" action = "">
         Enter name: <input type = "text" name = "customer"/>
         <input type = "button" value = "Set Cookie" onclick = "WriteCookie()"/>
      </form>      
   </body>
</html>
```

#### 输出

[/javascript/src/setting_cookies.htm](/javascript/src/setting_cookies.htm)

## 删除 Cookie

有时您会想要删除 cookie，以便后续读取 cookie 的尝试不会返回任何内容。为此，您只需将到期日期设置为过去的时间即可。

#### 例子

尝试以下示例。它说明了如何通过将 cookie 的到期日期设置为当前日期后一个月来删除 cookie。

[现场演示](http://tpcg.io/pPp4ZY)

```html
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function WriteCookie() {
               var now = new Date();
               now.setMonth( now.getMonth() - 1 );
               cookievalue = escape(document.myform.customer.value) + ";"

               document.cookie = "name=" + cookievalue;
               document.cookie = "expires=" + now.toUTCString() + ";"
               document.write("Setting Cookies : " + "name=" + cookievalue );
            }
          //-->
      </script>      
   </head>

   <body>
      <form name = "myform" action = "">
         Enter name: <input type = "text" name = "customer"/>
         <input type = "button" value = "Set Cookie" onclick = "WriteCookie()"/>
      </form>      
   </body>
</html>
```

#### 输出

[/javascript/src/deleting_cookies.htm](/javascript/src/deleting_cookies.htm)