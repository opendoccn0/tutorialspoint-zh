# XPath - 快速指南

* * *

# XPath - 概述

**在**学习XPath之前，我们首先应该了解XSL，它代表可**扩展**样式**表**语言。它与 XML 类似，就像 CSS 与 HTML 类似。

 **## 需要 XSL

对于 HTML 文档，标签是预定义的，例如 table、div、span 等。浏览器知道如何向它们添加样式并使用 CSS 样式显示它们。但对于 XML 文档，标签不是预定义的。为了理解 XML 文档并为其设计样式，**万维网联盟 (W3C)**开发了 XSL，它可以充当基于 XML 的样式表语言。XSL 文档指定浏览器应如何呈现 XML 文档。

以下是 XSL 的主要部分 -

*   **XSLT** - 用于将 XML 文档转换为各种其他类型的文档。

*   **XPath** - 用于导航 XML 文档。

*   **XSL-FO** - 用于格式化 XML 文档。

## 什么是 XPath？

XPath 是万维网联盟 (W3C) 的官方推荐。它定义了一种在 XML 文件中查找信息的语言。它用于遍历 XML 文档的元素和属性。XPath提供了各种类型的表达式，可用于从XML文档中查询相关信息。

*   **结构定义**- XPath 定义 XML 文档的各个部分，如元素、属性、文本、命名空间、处理指令、注释和文档节点

*   **路径表达式**- XPath 提供强大的路径表达式选择 XML 文档中的节点或节点列表。

*   **标准函数**- XPath 提供了丰富的标准函数库，用于操作字符串值、数值、日期和时间比较、节点和 QName 操作、序列操作、布尔值等。

*   **XSLT 的主要部分**- XPath 是 XSLT 标准的主要元素之一，必须具备相关知识才能使用 XSLT 文档。

*   **W3C 推荐**- XPath 是万维网联盟 (W3C) 的官方推荐。

使用 XPath 时应牢记以下几点 -

*   XPath 是[XSLT](/xslt/index.htm)标准的核心组件。
*   如果没有 XPath，XSLT 就无法工作。
*   XPath 是 XQuery 和 XPointer 的基础。

# XPath - 表达式

XPath 表达式通常定义一种模式以选择一组节点。XSLT 使用这些模式来执行转换，或者 XPointer 使用这些模式来实现寻址目的。

XPath 规范指定了七种类型的节点，这些节点可以作为 XPath 表达式执行的输出。

*   根
*   元素
*   文本
*   属性
*   评论
*   加工说明
*   命名空间

XPath 使用路径表达式从 XML 文档中选择节点或节点列表。

以下是从 XML 文档中选择任何节点/节点列表的有用路径和表达式的列表。

| 编号 | 表达与描述 |
| 1 | **节点名称**选择具有给定名称“nodename”的所有节点 |
| 2 | **/**从根节点开始选择 |
| 3 | **//**选择从与选择匹配的当前节点开始 |
| 4 | **。**选择当前节点 |
| 5 | **..**选择当前节点的父节点 |
| 6 | **@**选择属性 |
| 7 | **学生**示例 - 选择名为“student”的所有节点 |
| 8 | **班级/学生**示例 - 选择属于班级子级的所有学生元素 |
| 9 | **//学生**选择所有学生元素，无论它们位于文档中的位置 |

## 例子

在此示例中，我们创建了一个示例 XML 文档 Students.xml 及其样式表文档**Students.xsl ，该文档使用各种 XSL 标记的****select**属性下的 XPath 表达式来获取卷号、名字、姓氏、昵称和标记的值每个学生节点。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">  

   <xsl:template match = "/">
      <html>
         <body>
            <h2>Students</h2>
            <table border = "1">
               <tr bgcolor = "#9acd32">
                  <th>Roll No</th>
                  <th>First Name</th>
                  <th>Last Name</th>
                  <th>Nick Name</th>
                  <th>Marks</th>
               </tr>
               <xsl:for-each select = "class/student">
                  <tr>
                     <td> <xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>
                  </tr>
               </xsl:for-each>
            </table>
         </body>
      </html>
   </xsl:template>

</xsl:stylesheet>

```

### 验证输出

![XPath 表达式输出](img/e069b5066cf9d7c58996ffdd76b9a684.png)

# XPath - 节点

在本章中，我们将详细了解 XPath 表达式，涵盖常见的节点类型、XPath 定义和句柄。

| 编号 | 节点类型和描述 |
| 1 | [根](/xpath/xpath_root.htm)XML 文档的根元素节点。 |
| 2 | [元素](/xpath/xpath_element.htm)元素节点。 |
| 3 | [文本](/xpath/xpath_text.htm)元素节点的文本。 |
| 4 | [属性](/xpath/xpath_attribute.htm)元素节点的属性。 |
| 5 | [评论](/xpath/xpath_comment.htm)评论 |

# XPath - 绝对路径

位置路径指定节点在XML文档中的位置。该路径可以是绝对路径或相对路径。如果位置路径以根节点或以“/”开头，则它是绝对路径。以下是一些使用绝对路径定位元素的示例。

**/class/student** - 在类根节点中选择学生节点。

```
<xsl:for-each select = "/class/student">

```

**/class/student/firstname** - 选择班级根节点中学生节点的名字。

```
<p><xsl:value-of select = "/class/student/firstname"/></p>

```

## 例子

在此示例中，我们创建了一个示例 XML 文档**Students.xml**及其使用 XPath 表达式的样式表文档**Students.xsl 。**

以下是使用的示例 XML。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">  

   <xsl:template match = "/" >
      <html>
         <body>
            <h3>Details of each Students. </h3>
            <table border = "1">
               <tr bgcolor = "#9acd32">
                  <th>Roll No</th>
                  <th>First Name</th>
                  <th>Last Name</th>
                  <th>Nick Name</th>
                  <th>Marks</th>		 
               </tr>	

               <tr>
                  <td><xsl:value-of select = "/class/student[1]/@rollno"/></td>
                  <td><xsl:value-of select = "/class/student[1]/firstname"/></td>
                  <td><xsl:value-of select = "/class/student[1]/lastname"/></td>
                  <td><xsl:value-of select = "/class/student[1]/nickname"/></td>
                  <td><xsl:value-of select = "/class/student[1]/marks"/></td>		 
               </tr>

               <tr>
                  <td>
                     <xsl:value-of select = "/class/student/@rollno"/>
                  </td>
                  <td><xsl:value-of select = "/class/student[2]/firstname"/></td>
                  <td><xsl:value-of select = "/class/student[2]/lastname"/></td>
                  <td><xsl:value-of select = "/class/student[2]/nickname"/></td>
                  <td><xsl:value-of select = "/class/student[2]/marks"/></td>		 
               </tr>

               <tr>
                  <td>
                     <xsl:value-of select = "/class/student[3]/@rollno"/>
                  </td>
                  <td><xsl:value-of select = "/class/student[3]/firstname"/></td>
                  <td><xsl:value-of select = "/class/student[3]/lastname"/></td>
                  <td><xsl:value-of select = "/class/student[3]/nickname"/></td>
                  <td><xsl:value-of select = "/class/student[3]/marks"/></td>		 
               </tr>

            </table> 

         </body>
      </html>
   </xsl:template>
</xsl:stylesheet>

```

### 验证输出

![XPath 绝对路径输出](img/e069b5066cf9d7c58996ffdd76b9a684.png)

# XPath - 相对路径

位置路径指定节点在XML文档中的位置。该路径可以是绝对路径或相对路径。如果位置路径以我们选择的节点开头，那么它就是相对路径。

以下是使用相对路径定位元素的几个示例。

**名字**- 选择与学生节点相关的名字。

```
<p><xsl:value-of select = "firstname"/></p>

```

## 例子

在此示例中，我们创建了一个示例 XML 文档**Students.xml**及其使用 XPath 表达式的样式表文档**Students.xsl 。**

以下是使用的示例 XML。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">

   <xsl:template match = "/" >
      <html>
         <body>
            <h3>Details of each Students. </h3>
            <table border = "1">
               <tr bgcolor = "#9acd32">
                  <th>Roll No</th>
                  <th>First Name</th>
                  <th>Last Name</th>
                  <th>Nick Name</th>
                  <th>Marks</th>		 
               </tr>		 

               <xsl:for-each select = "/class/student">
                  <tr>
                     <td><xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>		 
                  </tr>
               </xsl:for-each>
            </table> 
         </body>
      </html>
   </xsl:template>
</xsl:stylesheet>

```

### 验证输出

![XPath 相对路径输出](img/e069b5066cf9d7c58996ffdd76b9a684.png)

# XPath - 轴

由于位置路径使用绝对或相对路径定义节点的位置，因此轴用于通过元素的关系（如**父元素、子元素、兄弟元素**等）来标识元素。轴之所以如此命名，是因为它们指的是元素相对于元素所在的轴。元素。

以下是各种轴值的列表。

| 编号 | 轴和描述 |
| 1 | **祖先**表示当前节点的祖先，包括父节点直到根节点。 |
| 2 | **祖先或自我**代表当前节点及其祖先。 |
| 3 | **属性**代表当前节点的属性。 |
| 4 | **孩子**代表当前节点的子节点。 |
| 5 | **后裔**代表当前节点的后代。后代包括该节点的子节点直至叶节点（不再有子节点）。 |
| 6 | **后代或自己**代表当前节点及其后代。 |
| 7 | **下列的**表示当前节点之后的所有节点。 |
| 8 | **跟随兄弟姐妹**表示上下文节点的以下同级节点。兄弟节点与当前节点处于同一级别并共享其父节点。 |
| 9 | **名称空间**表示当前节点的命名空间。 |
| 10 | **家长**代表当前节点的父节点。 |
| 11 | **前**表示当前节点之前（即在其开始标记之前）的所有节点。 |
| 12 | **自己**代表当前节点。 |

以下是有关轴使用的一些示例。

**名字**- 选择与学生节点相关的名字。

```
<p><xsl:value-of select = "firstname"/></p>
<xsl:value-of select = "/class/student/preceding-sibling::comment()"/>

```

## 例子

在此示例中，我们创建了一个示例 XML 文档**Students.xml**及其使用 XPath 表达式的样式表文档**Students.xsl 。**

以下是使用的示例 XML。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <!-- Comment: This is a list of student -->
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform"> 

   <xsl:template match = "/" >
      <html>
         <body>  
            <xsl:value-of select = "/class/student/preceding-sibling::comment()"/>
            <br/>
            <xsl:text>First Student: </xsl:text>
            <xsl:value-of select = "/class/student/child::firstname" />    
         </body>
      </html>
   </xsl:template>
</xsl:stylesheet>

```

### 验证输出

![XPath 轴](img/ac1aeaceb881e187971efb75e76c5b76.png)

# XPath - 运算符

在本章中，我们将详细了解 XPath 运算符和函数，涵盖常用的 XPath**定义**和**句柄**。XPath 定义了节点、字符串、数字和布尔类型上的运算符和函数。

以下是我们要讨论的列表。

| 编号 | 运算符/功能和说明 |
| 1 | [比较运算符](/xpath/xpath_comparison_operators.htm)用于比较值的比较运算符。 |
| 2 | [布尔运算符](/xpath/xpath_boolean_operators.htm)布尔运算符用于检查“与”、“或”和“非”功能。 |
| 3 | [数字函数/运算符](/xpath/xpath_number_operators.htm)数字上的运算符/函数。 |
| 4 | [字符串函数](/xpath/xpath_string_functions.htm)各种字符串函数。 |
| 5 | [节点函数/运算符](/xpath/xpath_node_functions.htm)作用于节点的各种函数和运算符。 |

# XPath - 通配符

XPath 在要与 XPath 表达式一起使用的节点上定义以下通配符。

| 编号 | 通配符和描述 |
| 1 | *****用于匹配任意节点。 |
| 2 | **。**用于匹配上下文中的当前节点。 |
| 3 | **@***用于匹配任何属性 |
| 4 | **节点（）**用于匹配任何类型的节点 |

## 例子

此示例通过迭代每个学生来创建一个包含 <student> 元素及其详细信息的表。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">

   <xsl:template match = "/">
      <html>
         <body>
            <h2>Students</h2>
            <xsl:apply-templates select = "class/*" />
         </body>
      </html>
   </xsl:template>

   <xsl:template match = "class/*">
      <xsl:apply-templates select = "@rollno" />
      <xsl:apply-templates select = "firstname" />
      <xsl:apply-templates select = "lastname" />
      <xsl:apply-templates select = "nickname" />
      <xsl:apply-templates select = "marks" />
      <br />
   </xsl:template>

   <xsl:template match = "@rollno">
      <span style = "font-size = 22px;">
         <xsl:value-of select = "." />
      </span>
      <br />
   </xsl:template>

   <xsl:template match = "firstname">
      First Name:<span style = "color:blue;">
         <xsl:value-of select = "." />
      </span>
      <br />
   </xsl:template>

   <xsl:template match = "lastname">
      Last Name:<span style = "color:green;">
         <xsl:value-of select = "." />
      </span>
      <br />
   </xsl:template>

   <xsl:template match = "nickname">
      Nick Name:<span style = "color:red;">
         <xsl:value-of select = "." />
      </span>
      <br />
   </xsl:template>

   <xsl:template match = "marks">
      Marks:<span style = "color:gray;">
         <xsl:value-of select = "." />
      </span>
      <br />
   </xsl:template>

</xsl:stylesheet>

```

### 验证输出

![格式化通配符输出](img/56bb268c93fa0effaadc5d8a6316bf48.png)

# XPath - 谓词

谓词是指写在方括号中的 XPath 表达式。它是指在某种条件下限制节点集中选定的节点。例如，

| 编号 | 谓词和描述 |
| 1 | **/班级/学生[1]**选择作为班级元素的子元素的第一个学生元素。 |
| 2 | **/班级/学生[最后（）]**选择最后一个学生元素，它是班级元素的子元素。 |
| 3 | **/班级/学生[@rolllno = 493]**选择 rollno 493 的学生元素。 |
| 4 | **/班级/学生[分数>85]**选择分数 > 85 的学生元素。 |

## 例子

此示例通过迭代每个学生来创建一个包含 <student> 元素及其详细信息的表。它计算学生节点的位置，然后打印学生详细信息以及序列号。

### 学生.xml

```
<?xml version = "1.0"?>
<?xml-stylesheet type = "text/xsl" href = "students.xsl"?>
<class>
   <student rollno = "393">
      <firstname>Dinkar</firstname>
      <lastname>Kad</lastname>
      <nickname>Dinkar</nickname>
      <marks>85</marks>
   </student>
   <student rollno = "493">
      <firstname>Vaneet</firstname>
      <lastname>Gupta</lastname>
      <nickname>Vinni</nickname>
      <marks>95</marks>
   </student>
   <student rollno = "593">
      <firstname>Jasvir</firstname>
      <lastname>Singh</lastname>
      <nickname>Jazz</nickname>
      <marks>90</marks>
   </student>
</class>

```

### 学生.xsl

```
<?xml version = "1.0" encoding = "UTF-8"?>
<xsl:stylesheet version = "1.0"
   xmlns:xsl = "http://www.w3.org/1999/XSL/Transform">  

   <xsl:template match = "/">
      <html>
         <body>
            <h2>Students</h2>
            <table border = "1">
               <tr bgcolor = "#9acd32">	 
                  <th>Roll No</th>
                  <th>First Name</th>
                  <th>Last Name</th>
                  <th>Nick Name</th>
                  <th>Marks</th>	  
               </tr>

               <xsl:for-each select = "/class/student[1]">
                  <tr>	 
                     <td><xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>	 
                  </tr>	
               </xsl:for-each>

               <xsl:for-each select = "/class/student[last()]">
                  <tr>	 
                     <td><xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>	 
                  </tr>	
               </xsl:for-each>

               <xsl:for-each select = "/class/student[@rollno = 493]">
                  <tr>	 
                     <td><xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>	 
                  </tr>	
               </xsl:for-each>

               <xsl:for-each select = "/class/student[marks > 85]">
                  <tr>	 
                     <td><xsl:value-of select = "@rollno"/></td>
                     <td><xsl:value-of select = "firstname"/></td>
                     <td><xsl:value-of select = "lastname"/></td>
                     <td><xsl:value-of select = "nickname"/></td>
                     <td><xsl:value-of select = "marks"/></td>	 
                  </tr>	
               </xsl:for-each>

            </table>

         </body>
      </html>
   </xsl:template>
</xsl:stylesheet>

```

### 验证输出

![格式化谓词输出](img/1ae53f2edd11dc77e7187d103a491a10.png)**