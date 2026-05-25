# Java BeanUtils - RowSetDynaClass

* * *

## 描述

RowSetDynaClass在创建显示结果的实例时复制 DynaBeans 内存中*未*公开的数据，并使用此类，您可以在处理返回的实际数据之前关闭 ResultSet 数据。该类的缺点是，您需要为复制结果数据付出内存成本。在Web应用程序过程中更有用。

*RowSetDynaClass*的主要特点是：

*   它可以用来实现*java.io.Serialized*（Serialized是一个不包含任何具体方法的接口）来使类序列化和反序列化。

*   您可以使用此类将 SQL 查询的结果传输到基于 Java 的远程客户端应用程序（例如小程序）。

*RowSetDynaClass*的使用模式如下所示：

```
Connection cn = ...;  // Obtain the connection 
Statement st = cn.createStatement();
ResultSet rs = st.executeQuery("SELECT ...");
RowSetDynaClass dc = new RowSetDynaClass(rs);
rs.close();
st.close();
...;                    // Returns the connection
List rows = dc.getRows();
...;                   // Processes the rows as desired

```