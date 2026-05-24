# MVC 框架 - 布局

* * *

MVC 中使用布局来为应用程序的所有页面提供一致的外观和感觉。它与定义母版页相同，但 MVC 提供了更多功能。

## 创建 MVC 布局

**步骤 1** - 创建一个以 Internet 应用程序为模板的示例 MVC 应用程序，并在 Web 应用程序的根目录中创建一个 Content 文件夹。

![添加新内容文件夹](img/b458a8f419985d7da13d564661879747.png)

![添加新内容文件夹](img/6534ab35bcb3d1a2b8b8765ddd85363c.png)

**步骤 2** - 在 CONTENT 文件夹下创建一个名为 MyStyleSheet.css 的样式表文件。该 CSS 文件将包含一致的 Web 应用程序页面设计所需的所有 CSS 类。

![创建新的CSS](img/f93124a93495b7e54b6cb16ef2104072.png)

![创建新的 CSS 1](img/f0e09a9386f305239bad0a2d7a8d0a4a.png)

**步骤 3** - 在 View 文件夹下创建一个 Shared 文件夹。

![共享视图文件夹](img/e61dbfbf0d9f82834678f966ccb78fba.png)

![共享视图文件夹 1](img/40741cc50150c99748da46b88f0993b4.png)

**步骤 4** - 在共享文件夹下创建 MasterLayout.cshtml 文件。文件 MasterLayout.cshtml 表示应用程序中每个页面的布局。右键单击解决方案资源管理器中的共享文件夹，然后转到添加项目并单击查看。复制以下布局代码。

![MVC 主布局](img/b5bbfbd4b4cd7982eef1fc6b67cf6213.png)

### 布局代码

```
<!DOCTYPE html> 

<html lang = "en"> 
   <head> 
      <meta charset = "utf-8" /> 
      <title>@ViewBag.Title - Tutorial Point</title> 
      <link href = "~/favicon.ico" rel = "shortcut icon" type = "image/x-icon" />
      <link rel = "stylesheet" href = "@Url.Content("~/Content/MyStyleSheet.css")" />
   </head> 

   <body> 
      <header> 

         <div class = "content-wrapper"> 
            <div class = "float-left"> 
               <p class = "site-title"> 
                  @Html.ActionLink("Tutorial Point", "Index", "Home")
               </p> 
            </div> 

            <div class = "float-right">
               <nav> 
                  <ul id = "menu"> 
                     <li>@Html.ActionLink("Home", "Index", "Home")</li> 
                      <li>@Html.ActionLink("About", "About", "Home")</li>
                  </ul> 
               </nav> 
            </div> 
         </div> 

      </header>
      <div id = "body"> 
         @RenderSection("featured", required: false) 
         <section class = "content-wrapper main-content clear-fix"> 
            @RenderBody() 
         </section> 
      </div>

      <footer>
         <div class = "content-wrapper">
            <div class = "float-left"> 
               <p>© @DateTime.Now.Year - Tutorial Point</p> 
            </div> 
         </div> 
      </footer>

   </body>
</html>

```

在这个布局中，我们使用了 HTML 帮助器方法和其他一些系统定义的方法，因此让我们一一看看这些方法。

*   **Url.Content()** - 此方法指定我们在视图代码中使用的任何文件的路径。它将虚拟路径作为输入并返回绝对路径。

*   **Html.ActionLink()** - 此方法呈现链接到某些控制器操作的 HTML 链接。第一个参数指定显示名称，第二个参数指定操作名称，第三个参数指定控制器名称。

*   **RenderSection()** - 指定我们想要在模板中的该位置显示的部分的名称。

*   **RenderBody()** - 渲染关联视图的实际主体。

**步骤 5** - 最后，打开 Views 文件夹内的 _ViewStart.cshtml 文件并添加以下代码 -

```
@{ 
   Layout = "~/Views/Shared/_Layout.cshtml"; 
}

```

如果该文件不存在，您可以使用该名称创建文件。

**步骤 6** - 现在运行应用程序以查看修改后的主页。

![MVC 主布局](img/1bbf411ac2bd85b762614163ca5bc177.png)