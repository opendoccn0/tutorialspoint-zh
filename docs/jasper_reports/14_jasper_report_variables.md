# 报告变量

* * *

报表变量是构建在报表表达式之上的特殊对象。

报告变量简化了以下任务 -

*   报告表达式，在整个报告模板中大量使用。这些表达式只能使用报表变量声明一次。

*   报表变量可以根据相应的表达式值进行各种计算，例如计数、总和、平均值、最低、最高、方差等。

如果在报表设计中定义了变量，则表达式中的新变量可以引用这些变量。因此，在报表设计中声明变量的顺序很重要。

## 变量声明

变量声明如下 -

```
<variable name = "CityNumber" class = "java.lang.Integer" incrementType = "Group"
   incrementGroup = "CityGroup" calculation = "Count">
   <variableExpression>
      <![CDATA[Boolean.TRUE]]>
   </variableExpression>
</variable>

```

如上所示，<variable> 元素包含许多属性。这些属性总结如下 -

### 名称属性

与*parameters*和*fields*类似，</variable>元素的*name属性是强制的。*它允许通过报表表达式中声明的名称来引用变量。

### 类属性

class属性也是必需的，它指定变量值的类名称*。*它的默认值为*java.lang.String*。在报告编译时和报告填充时，都可以将其更改为类路径中可用的任何类。引擎负责使用 $V{} 标记的报告表达式中的类型转换，因此不需要手动类型转换。

### 计算

该属性确定 - 填写报告时对变量执行什么计算。以下小节描述了 <variable> 元素的计算属性的所有可能值。

*   *Average* - 变量值是变量表达式的每个非空值的平均值。仅对数字变量有效。

*   *计数*- 变量值是变量表达式的非空实例的计数。

*   *First* - 变量值是变量表达式的第一个实例的值。后续值将被忽略。

*   *最高*- 变量值是变量表达式的最高值。

*   *最低*- 变量值是报告中变量表达式的最低值。

*   *Nothing* - 不对变量执行任何计算。

*   *StandardDeviation* - 变量值是与报告表达式匹配的所有非空值的标准差。仅对数字变量有效。

*   *Sum* - 变量值是报表表达式返回的所有非空值的总和。

*   *系统*- 变量值是自定义计算（使用 JasperReports 的 scriptlet 功能自己计算该变量的值）。

*   *方差*- 变量值是通过评估报告变量表达式返回的所有非空值的方差。

### 增量器工厂类

该属性确定在填充报表上的当前记录时用于计算变量值的类。默认值是任何实现**net.sf.jasperreports.engine.fill.JRIncrementerFactory**的类。引擎将使用工厂类在运行时根据变量的*计算属性集实例化增量对象。*

### 增量类型

这决定了何时重新计算变量的值。该属性使用值，如下所示 -

*   *列*- 在每列末尾重新计算变量值。

*   *Group* - 当由incrementGroup 指定的组更改时，将重新计算变量值。

*   *None* - 每条记录都会重新计算变量值。

*   *页面*- 变量值在每页末尾重新计算。

*   *报告*- 变量值在报告结束时重新计算一次。

### 增量组

*当incrementType*为*Group*时，这确定了重新计算变量值的组的名称。这采用 JRXML 报告模板中声明的任何组的名称。

### 重置类型

这决定了变量值何时重置。该属性使用值，如下所示 -

*   *列*- 变量值在每列的开头重置。

*   *Group* - 当由incrementGroup指定的组发生变化时，变量值被重置。

*   *None* - 变量值永远不会重置。

*   *页*- 变量值在每页的开头重置。

*   *报告*- 变量值仅在报告开始时重置一次。

### 重置群组

*当resetType*为*Group*时，这确定了重置变量值的组的名称。该属性的值将是 JRXML 报告模板中声明的任何组的名称。

## 内置报告变量

有一些内置系统变量可以在表达式中使用，如下所示 -

| 序号 | 变量名称和描述 |
| 1 | **第_页**该变量的值是其当前页码。*它可用于使用 JasperReports 文本字段元素的特殊功能（ evaluationTime*属性）显示当前页码和总页数。 |
| 2 | **COLUMN_NUMBER**该变量包含当前的列号。 |
| 3 | **REPORT_COUNT 个**该报告变量包含已处理的记录总数。 |
| 4 | **第_COUNT页**该变量包含生成当前页面时处理的记录数。 |
| 5 | **COLUMN_COUNT 个**该变量包含生成当前列时处理的记录数。 |
| 6 | **组名_COUNT**该变量的名称源自其对应的组的名称，并带有 _COUNT 序列后缀。该变量包含当前组中的记录数。 |

## 例子

让我们将一个变量（**countNumber**）添加到现有的报告模板（第 1 章[报告设计](/jasper_reports/jasper_report_designs.htm)）中。我们将为每个记录添加计数前缀。修改后的报告模板（jasper_report_template.jrxml）如下。将其保存到 C:\tools\jasperreports-5.0.1\test 目录 -

```
<?xml version = "1.0"?>
<!DOCTYPE jasperReport PUBLIC
   "//JasperReports//DTD Report Design//EN"
   "http://jasperreports.sourceforge.net/dtds/jasperreport.dtd">

<jasperReport xmlns = "http://jasperreports.sourceforge.net/jasperreports"
   xmlns:xsi = "http://www.w3.org/2001/XMLSchema-instance"
   xsi:schemaLocation = "http://jasperreports.sourceforge.net/jasperreports
   http://jasperreports.sourceforge.net/xsd/jasperreport.xsd"
   name = "jasper_report_template" pageWidth = "595"
   pageHeight = "842" columnWidth = "515"
   leftMargin = "40" rightMargin = "40" topMargin = "50" bottomMargin = "50">

   <parameter name = "ReportTitle" class = "java.lang.String"/>
   <parameter name = "Author" class = "java.lang.String"/>

   <queryString>
      <![CDATA[]]>
   </queryString>

   <field name = "country" class = "java.lang.String">
      <fieldDescription>
         <![CDATA[country]]>
      </fieldDescription>
   </field>

   <field name = "name" class = "java.lang.String">
      <fieldDescription>
         <![CDATA[name]]>
      </fieldDescription>
   </field>

   <variable name = "countNumber" class = "java.lang.Integer" calculation = "Count">
      <variableExpression>
         <![CDATA[Boolean.TRUE]]>
      </variableExpression>
   </variable>

   <title>
      <band height = "70">

         <line>
            <reportElement x = "0" y = "0" width = "515" height = "1"/>
         </line>

         <textField isBlankWhenNull = "true" bookmarkLevel = "1">
            <reportElement x = "0" y = "10" width = "515" height = "30"/>

            <textElement textAlignment = "Center">
               <font size = "22"/>
            </textElement>

            <textFieldExpression class = "java.lang.String">
               <![CDATA[$P{ReportTitle}]]>
            </textFieldExpression>

            <anchorNameExpression>
               <![CDATA["Title"]]>
            </anchorNameExpression>
         </textField>

         <textField isBlankWhenNull = "true">
            <reportElement  x = "0" y = "40" width = "515" height = "20"/>

            <textElement textAlignment = "Center">
               <font size = "10"/>
            </textElement>

            <textFieldExpression class = "java.lang.String">
               <![CDATA[$P{Author}]]>
            </textFieldExpression>
         </textField>

      </band>
   </title>

   <columnHeader>
      <band height = "23">

         <staticText>
            <reportElement mode = "Opaque" x = "0" y = "3" width = "535"	height = "15"
               backcolor = "#70A9A9" />

            <box>
               <bottomPen lineWidth = "1.0" lineColor = "#CCCCCC" />
            </box>

            <textElement />

            <text>
               <![CDATA[]]>
            </text>
         </staticText>

         <staticText>
            <reportElement x = "414" y = "3" width = "121" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font isBold = "true" />
            </textElement>

            <text><![CDATA[Country]]></text>
         </staticText>

         <staticText>
            <reportElement x = "0" y = "3" width = "136" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font isBold = "true" />
            </textElement>

            <text><![CDATA[Name]]></text>
         </staticText>

      </band>
   </columnHeader>

   <detail>
      <band height = "16">

         <staticText>
            <reportElement mode = "Opaque" x = "0" y = "0" width = "535" height = "14"
               backcolor = "#E5ECF9" />

            <box>
               <bottomPen lineWidth = "0.25" lineColor = "#CCCCCC" />
            </box>

            <textElement />

            <text>
               <![CDATA[]]>
            </text>
         </staticText>

         <textField>
            <reportElement x = "414" y = "0" width = "121" height = "15" />

            <textElement textAlignment = "Center" verticalAlignment = "Middle">
               <font size = "9" />
            </textElement>

            <textFieldExpression class = "java.lang.String">
               <![CDATA[$F{country}]]>
            </textFieldExpression>
         </textField>

         <textField>
            <reportElement x = "0" y = "0" width = "136" height = "15" />
            <textElement textAlignment = "Center" verticalAlignment = "Middle" />

            <textFieldExpression class = "java.lang.String">
               <![CDATA["  " + String.valueOf($V{countNumber}) +"."+$F{name}]]>
            </textFieldExpression>
         </textField>

      </band>
   </detail>

</jasperReport>

```

报告填写的java代码保持不变。文件**C:\tools\jasperreports-5.0.1\test\src\com\tutorialspoint\JasperReportFill.java**的内容如下 -

```
package com.tutorialspoint;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

import net.sf.jasperreports.engine.JRException;
import net.sf.jasperreports.engine.JasperFillManager;
import net.sf.jasperreports.engine.data.JRBeanCollectionDataSource;

public class JasperReportFill {
   @SuppressWarnings("unchecked")
   public static void main(String[] args) {
      String sourceFileName =
      "C://tools/jasperreports-5.0.1/test/jasper_report_template.jasper";

      DataBeanList DataBeanList = new DataBeanList();
      ArrayList<DataBean> dataList = DataBeanList.getDataBeanList();

      JRBeanCollectionDataSource beanColDataSource =
      new JRBeanCollectionDataSource(dataList);

      Map parameters = new HashMap();
      /**
       * Passing ReportTitle and Author as parameters
       */
      parameters.put("ReportTitle", "List of Contacts");
      parameters.put("Author", "Prepared By Manisha");

      try {
         JasperFillManager.fillReportToFile(
         sourceFileName, parameters, beanColDataSource);
      } catch (JRException e) {
         e.printStackTrace();
      }
   }
}

```

**POJO 文件C:\tools\jasperreports-5.0.1\test\src\com\tutorialspoint\DataBean.java**的内容如下 -

```
package com.tutorialspoint;

public class DataBean {
   private String name;
   private String country;

   public String getName() {
      return name;
   }

   public void setName(String name) {
      this.name = name;
   }

   public String getCountry() {
      return country;
   }

   public void setCountry(String country) {
      this.country = country;
   }
}

```

文件**C:\tools\jasperreports-5.0.1\test\src\com\tutorialspoint\DataBeanList.java**的内容如下 -

```
package com.tutorialspoint;

import java.util.ArrayList;

public class DataBeanList {
   public ArrayList<DataBean> getDataBeanList() {
      ArrayList<DataBean> dataBeanList = new ArrayList<DataBean>();

      dataBeanList.add(produce("Manisha", "India"));
      dataBeanList.add(produce("Dennis Ritchie", "USA"));
      dataBeanList.add(produce("V.Anand", "India"));
      dataBeanList.add(produce("Shrinath", "California"));

      return dataBeanList;
   }

   /**
    * This method returns a DataBean object,
    * with name and country set in it.
    */
   private DataBean produce(String name, String country) {
      DataBean dataBean = new DataBean();
      dataBean.setName(name);
      dataBean.setCountry(country);

      return dataBean;
   }
}

```

## 报告生成

我们将使用常规 ANT 构建过程来编译并执行上述文件。文件 build.xml（保存在目录 C:\tools\jasperreports-5.0.1\test 下）的内容如下所示。

[导入文件 - baseBuild.xml 从“环境设置”](/jasper_reports/jasper_environment_setup.htm)一章中选取，应放置在与 build.xml 相同的目录中。

```
<?xml version = "1.0" encoding = "UTF-8"?>
<project name = "JasperReportTest" default = "viewFillReport" basedir = ".">

   <import file = "baseBuild.xml" />
   <target name = "viewFillReport" depends = "compile,compilereportdesing,run"
      description = "Launches the report viewer to preview
      the report stored in the .JRprint file.">

      <java classname = "net.sf.jasperreports.view.JasperViewer" fork = "true">
         <arg value = "-F${file.name}.JRprint" />
         <classpath refid = "classpath" />
      </java>
   </target>

   <target name = "compilereportdesing" description = "Compiles the JXML file and
      produces the .jasper file.">

      <taskdef name = "jrc"
         classname = "net.sf.jasperreports.ant.JRAntCompileTask">
         <classpath refid = "classpath" />
      </taskdef>

      <jrc destdir = ".">
         <src>
            <fileset dir = ".">
               <include name = "*.jrxml" />
            </fileset>
         </src>
         <classpath refid = "classpath" />
      </jrc>

   </target>

</project>

```

接下来，我们打开命令行窗口并进入build.xml所在的目录。最后，执行命令**ant -Dmain-class=com.tutorialspoint.JasperReportFill**（viewFullReport 是默认目标）：

```
C:\tools\jasperreports-5.0.1\test>ant -Dmain-class=com.tutorialspoint.JasperReportFill
Buildfile: C:\tools\jasperreports-5.0.1\test\build.xml

clean-sample:
   [delete] Deleting directory C:\tools\jasperreports-5.0.1\test\classes
   [delete] Deleting: C:\tools\jasperreports-5.0.1\test\jasper_report_template.jasper
   [delete] Deleting: C:\tools\jasperreports-5.0.1\test\jasper_report_template.jrprint

compile:
   [mkdir] Created dir: C:\tools\jasperreports-5.0.1\test\classes
   [javac] C:\tools\jasperreports-5.0.1\test\baseBuild.xml:28: warning:
   'includeantruntime' was not set, defaulting to build.sysclasspath=last;
   set to false for repeatable builds
   [javac] Compiling 7 source files to C:\tools\jasperreports-5.0.1\test\classes

compilereportdesing:
   [jrc] Compiling 1 report design files.
   [jrc] log4j:WARN No appenders could be found for logger
   (net.sf.jasperreports.engine.xml.JRXmlDigesterFactory).
   [jrc] log4j:WARN Please initialize the log4j system properly.
   [jrc] log4j:WARN See http://logging.apache.org/log4j/1.2/faq.html#noconfig
   for more info.
   [jrc] File : C:\tools\jasperreports-5.0.1\test\jasper_report_template.jrxml ... OK.

run:
   [echo] Runnin class : com.tutorialspoint.JasperReportFill
   [java] log4j:WARN No appenders could be found for logger
   (net.sf.jasperreports.extensions.ExtensionsEnvironment).
   [java] log4j:WARN Please initialize the log4j system properly.

viewFillReport:
   [java] log4j:WARN No appenders could be found for logger
   (net.sf.jasperreports.extensions.ExtensionsEnvironment).
   [java] log4j:WARN Please initialize the log4j system properly.

BUILD SUCCESSFUL
Total time: 18 seconds

```

作为上述编译的结果，JasperViewer 窗口将打开，如下面的屏幕所示 -

![Jasper 报告变量示例](img/07d617642e8cb0956e489dd06289cead.png)

在这里，我们看到每个记录都有计数前缀。