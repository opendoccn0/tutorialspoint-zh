# Apache IVY - 发布任务

发布任务用于将当前工件及其解析的描述符文件发布到提到的存储库。

让我们按照[IVY - 解决任务](/apache_ivy/apache_ivy_resolve.htm)章节中的描述创建`Tester.java`、`build.xml`和`ivy.xml`。

更新`build.xml`以使用`ivy`发布任务。首先我们将创建一个`jar`文件，然后发布它。

***build.xml***

```xml
<project name="test" default="resolve" xmlns:ivy="antlib:org.apache.ivy.ant">
   <property name = "build.dir" value = "build"/>
   <target name="resolve" description="resolve dependencies">
      <ivy:resolve />
   </target>
   <target name = "jar">
      <jar destfile = "${build.dir}/lib/application.jar"
         basedir = "${build.dir}/classes">      
         <manifest>
            <attribute name = "Main-Class" value = "com.tutorialspoint.Application"/>
         </manifest>
      </jar>
   </target>
   <target name="publish" depends="jar">
      <ivy:resolve />
      <ivy:publish resolver="local" pubrevision="1.0" overwrite="true">
         <artifacts pattern="${build.dir}/lib/[artifact].[ext]" />
      </ivy:publish>   
   </target>
</project>
```

以下是重要术语。

*   `解析器` - 用于发布的解析器。
*   `模式` - 定位工件的模式。

这里的发布任务首先构建`jar`，然后解决依赖关系，设置信息，然后将工件发布到本地存储库。

## 构建项目

因为我们已经准备好了所有文件。只需进入控制台即可。导航到`E:> ivy`文件夹并运行`ant`命令。

```bash
E:\ivy > ant publish
```

`Ivy`将开始行动，解决依赖关系，您将看到以下结果。

```
E:\ivy > ant publish
Buildfile: E:\ivy\build.xml

jar:

publish:
[ivy:resolve] :: Apache Ivy 2.5.0 - 20191020104435 :: https://ant.apache.org/ivy
/ ::
[ivy:resolve] :: loading settings :: url = jar:file:/E:/Apache/apache-ant-1.9.14
/lib/ivy-2.5.0.jar!/org/apache/ivy/core/settings/ivysettings.xml
[ivy:resolve] :: resolving dependencies :: com.tutorialspoint#test;1.0.0
[ivy:resolve]   confs: [default]
[ivy:resolve]   found commons-lang#commons-lang;2.6 in public
[ivy:resolve]   found junit#junit;3.8.1 in public
[ivy:resolve] :: resolution report :: resolve 121ms :: artifacts dl 15ms
      ---------------------------------------------------------------------
      |                  |            modules            ||   artifacts   |
      |       conf       | number| search|dwnlded|evicted|| number|dwnlded|
      ---------------------------------------------------------------------
      |      default     |   2   |   2   |   0   |   0   ||   4   |   0   |
      ---------------------------------------------------------------------
[ivy:publish] :: publishing :: com.tutorialspoint#test
[ivy:publish]   published application to C:\Users\Acer\.ivy2\local\com.tutorials
point\test\1.0\jars\application.jar
[ivy:publish]   published ivy to C:\Users\Acer\.ivy2\local\com.tutorialspoint\te
st\1.0\ivys\ivy.xml

BUILD SUCCESSFUL
Total time: 1 second
```

您可以在本地存储库中验证发布`ivy`工件。