# Kibana - 管理

* * *

Kibana 中的管理部分用于管理索引模式。在本章中，我们将讨论以下内容 -

*   创建不带时间过滤器字段的索引模式
*   使用时间过滤字段创建索引模式

## 创建不带时间过滤器字段的索引模式

为此，请转到 Kibana UI 并单击管理 -

![Kibana UI 管理](img/8f0376e6a0848f9f2327db5b05c3c887.png)

要使用 Kibana，我们首先必须创建从 elasticsearch 填充的索引。您可以从 Elasticsearch → 索引管理获取所有可用索引，如下所示 -

![Elasticsearch索引管理](img/e4197681e4c8671979582d16db280ed8.png)

目前elasticsearch有以上索引。文档计数告诉我们每个索引中可用的记录数。如果有任何索引被更新，文档计数将不断变化。主存储告诉上传的每个索引的大小。

要在 Kibana 中创建新索引，我们需要单击“索引模式”，如下所示 -

![指数模式](img/7e02043a75aa4fefb43099cdc8322407.png)

单击“索引模式”后，我们会看到以下屏幕 -

![指数形态屏幕](img/fedf2dec5ea5dcde18aa0f33fc39ba2d.png)

请注意，“创建索引模式”按钮用于创建新索引。回想一下，我们已经在本教程开始时创建了 statesdata-28.12.2018。

## 使用时间过滤字段创建索引模式

单击“创建索引模式”以创建新索引。

![时间过滤字段](img/a3802f69303792777e8dac763586535a.png)

显示来自elasticsearch的索引，选择一个来创建新索引。

![创建索引模式](img/321b283602e28eb84ec4ecc29579ac48.png)

现在，单击*下一步*。

下一步是配置设置，您需要输入以下内容 -

*   *时间过滤字段名称*用于根据时间过滤数据。下拉列表将显示索引中所有与时间和日期相关的字段。

在下图中，我们将*Visiting_Date*作为日期字段。选择*Visiting_Date*作为时间过滤器字段名称。

![时间过滤器字段名称](img/c7e6b1a89d24860252b9b331f8261dc6.png)

单击***创建索引模式***按钮以创建索引。完成后，它将显示索引medicalvisits-26.01.2019中存在的所有字段，如下所示 -

我们在索引medicalvisits-26.01.2019中有以下字段 -

```
["Visit_Status","Time_Delay","City","City_id","Patient_Age","Zipcode","Latitude 
","Longitude","Pathology","Visiting_Date","Id_type","Id_personal","Number_Home_
Visits","Is_Patient_Minor","Geo_point"].

```

该指数包含家庭医疗就诊的所有数据。从 Logstash 插入时，elasticsearch 添加了一些附加字段。

![医疗就诊](img/add45689140c4ad2e5c2b390d00a2362.png)

![医疗访问 Logstash](img/879e196bb38a03196d08071aa312f7e7.png)

![医疗就诊 Elasticsearch](img/41b11fe0c70c50f3d0100945d8a0e851.png)

![医疗就诊 Elasticsearch](img/6f46c6513577bafa9777e7621e279855.png)