# JSP-文件上传

* * *

在本章中，我们将讨论 JSP 中的文件上传。JSP 可以与 HTML 表单标记一起使用，以允许用户将文件上传到服务器。上传的文件可以是文本文件、二进制文件、图像文件或任何文档。

## 创建文件上传表单

现在让我们了解如何创建文件上传表单。以下 HTML 代码创建一个上传器表单。以下是需要注意的要点 -

*   表单**method**属性应设置为**POST**方法，不能使用GET方法。

*   表单**enctype**属性应设置为**multipart/form-data**。

*   表单**操作**属性应设置为 JSP 文件，该文件将在后端服务器处理文件上传。下面的例子是使用**uploadFile.jsp**程序文件上传文件。

*   **要上传单个文件，您应该使用属性type = "file" 的**单个**<input .../>**标记。要允许上传多个文件，请包含多个具有不同名称属性值的输入标签。浏览器将一个“浏览”按钮与每个按钮相关联。

 **```
<html>
   <head>
      <title>File Uploading Form</title>
   </head>

   <body>
      <h3>File Upload:</h3>
      Select a file to upload: <br />
      <form action = "UploadServlet" method = "post"
         enctype = "multipart/form-data">
         <input type = "file" name = "file" size = "50" />
         <br />
         <input type = "submit" value = "Upload File" />
      </form>
   </body>

</html>

```

这将显示以下结果。您现在可以从本地 PC 选择一个文件，当用户单击“上传文件”时，表单将与所选文件一起提交 -

```
File Upload − 
Select a file to upload − 

```

**注意**- 上面的形式只是虚拟形式，不会工作，您应该在您的机器上尝试上面的代码以使其工作。

## 编写后端JSP脚本

现在让我们定义一个存储上传文件的位置。您可以在程序中对此进行硬编码，也可以使用外部配置（例如web.xml 中的**context-param**元素）添加此目录名称，如下所示 -

```
<web-app>
....
<context-param> 
   <description>Location to store uploaded file</description> 
   <param-name>file-upload</param-name> 
   <param-value>
      c:\apache-tomcat-5.5.29\webapps\data\
   </param-value> 
</context-param>
....
</web-app>

```

**以下是UploadFile.jsp**的源代码。这可以处理一次上传多个文件。现在让我们在继续上传文件之前考虑以下事项。

*   以下示例依赖于**FileUpload**；确保类路径中有最新版本的**commons-fileupload.xxjar文件。**[您可以从https://commons.apache.org/fileupload/](https://commons.apache.org/fileupload/)下载它。

*   FileUpload依赖于Commons IO；确保类路径中有最新版本的**commons-io-xxjar文件。**[您可以从https://commons.apache.org/io/](https://commons.apache.org/io/)下载它。

*   在测试以下示例时，您应该上传一个小于*maxFileSize*的文件，否则文件将不会上传。

*   确保您已经提前创建了目录**c:\temp**和**c:\apache-tomcat5.5.29\webapps\data 。**

```
<%@ page import = "java.io.*,java.util.*, javax.servlet.*" %>
<%@ page import = "javax.servlet.http.*" %>
<%@ page import = "org.apache.commons.fileupload.*" %>
<%@ page import = "org.apache.commons.fileupload.disk.*" %>
<%@ page import = "org.apache.commons.fileupload.servlet.*" %>
<%@ page import = "org.apache.commons.io.output.*" %>

<%
   File file ;
   int maxFileSize = 5000 * 1024;
   int maxMemSize = 5000 * 1024;
   ServletContext context = pageContext.getServletContext();
   String filePath = context.getInitParameter("file-upload");

   // Verify the content type
   String contentType = request.getContentType();

   if ((contentType.indexOf("multipart/form-data") >= 0)) {
      DiskFileItemFactory factory = new DiskFileItemFactory();
      // maximum size that will be stored in memory
      factory.setSizeThreshold(maxMemSize);

      // Location to save data that is larger than maxMemSize.
      factory.setRepository(new File("c:\\temp"));

      // Create a new file upload handler
      ServletFileUpload upload = new ServletFileUpload(factory);

      // maximum file size to be uploaded.
      upload.setSizeMax( maxFileSize );

      try { 
         // Parse the request to get file items.
         List fileItems = upload.parseRequest(request);

         // Process the uploaded file items
         Iterator i = fileItems.iterator();

         out.println("<html>");
         out.println("<head>");
         out.println("<title>JSP File upload</title>");  
         out.println("</head>");
         out.println("<body>");

         while ( i.hasNext () ) {
            FileItem fi = (FileItem)i.next();
            if ( !fi.isFormField () ) {
               // Get the uploaded file parameters
               String fieldName = fi.getFieldName();
               String fileName = fi.getName();
               boolean isInMemory = fi.isInMemory();
               long sizeInBytes = fi.getSize();

               // Write the file
               if( fileName.lastIndexOf("\\") >= 0 ) {
                  file = new File( filePath + 
                  fileName.substring( fileName.lastIndexOf("\\"))) ;
               } else {
                  file = new File( filePath + 
                  fileName.substring(fileName.lastIndexOf("\\")+1)) ;
               }
               fi.write( file ) ;
               out.println("Uploaded Filename: " + filePath + 
               fileName + "<br>");
            }
         }
         out.println("</body>");
         out.println("</html>");
      } catch(Exception ex) {
         System.out.println(ex);
      }
   } else {
      out.println("<html>");
      out.println("<head>");
      out.println("<title>Servlet upload</title>");  
      out.println("</head>");
      out.println("<body>");
      out.println("<p>No file uploaded</p>"); 
      out.println("</body>");
      out.println("</html>");
   }
%>

```

现在尝试使用您在上面创建的 HTML 表单上传文件。当您尝试**http://localhost:8080/UploadFile.htm**时，它将显示以下结果。这将帮助您从本地计算机上传任何文件。

```
File Upload − 
Select a file to upload − 

```

如果您的 JSP 脚本工作正常，您的文件应该上传到**c:\apache-tomcat5.5.29\webapps\data\**目录中。**