# XSLT <排序>

* * *

<xsl:sort> 标记指定节点上的排序标准。

## 宣言

**以下是<xsl:sort>**元素的语法声明。

```
<xsl:sort 
   select = string-expression  
   lang = { nmtoken } 
   data-type = { "text" | "number" | QName } 
   order = { "ascending" | "descending" } 
   case-order = { "upper-first" | "lower-first" } > 
</xsl:sort> 

```

## 属性

| 先生编号 | 名称和描述 |
| 1 | **选择**节点的排序键。 |
| 2 | **郎**用于确定排序顺序的语言字母表。 |
| 3 | **数据类型**文本的数据类型。 |
| 4 | **命令**排序顺序。默认为“升序”。 |
| 5 | **案例顺序**字符串按大小写排序。默认为“上层优先”。 |

## 元素

| **出现次数** | 无限 |
| **父元素** | xsl:应用模板，xsl:for-each |
| **子元素** | 没有任何 |

## 演示示例

此示例创建一个 <student> 元素表，其属性为**rollno**及其子元素 <firstname>、<lastname>、<nickname> 和 <marks>，方法是迭代每个学生按名字排序。

**学生.xml**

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

**学生.xsl**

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

                  <xsl:sort select = "firstname"/> 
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

## 输出

![格式化排序输出](img/9bf466222cffe692188e8d608810f4db.png)