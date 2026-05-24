# 数据仓库 - 模式

* * *

Schema是整个数据库的逻辑描述。它包括所有记录类型的记录的名称和描述，包括所有关联的数据项和聚合。与数据库非常相似，数据仓库也需要维护模式。数据库使用关系模型，而数据仓库使用星型、Snowflake型和事实星座模型。在本章中，我们将讨论数据仓库中使用的模式。

## 星型模式

*   星型模式中的每个维度仅用一维表表示。

*   该维度表包含属性集。

*   下图展示了某公司在时间、项目、分支机构、地点四个维度的销售数据。

![启动架构](img/d5b065283a0e6d883edeead94bc6f826.png)

*   中心有一个事实表。它包含四个维度中每个维度的键。

*   事实表还包含属性，即销售美元和销售单位。

**注意**- 每个维度只有一个维度表，每个表保存一组属性。例如，位置维度表包含属性集{location_key, street, city,province_or_state,country}。这种限制可能会导致数据冗余。例如，“温哥华”和“维多利亚”这两个城市都位于加拿大不列颠哥伦比亚省。此类城市的条目可能会导致属性province_or_state 和country 上的数据冗余。

## Snowflake模式

*   Snowflake 架构中的某些维度表已标准化。

*   规范化将数据拆分到其他表中。

*   与星型模式不同，Snowflake模式中的维度表是标准化的。例如，星型模式中的商品维度表被规范化并拆分为两个维度表，即商品表和供应商表。

![Snowflake模式](img/e40b4e8244236342a178da277fc3d5d8.png)

*   现在，项目维度表包含属性 item_key、item_name、type、brand 和 seller-key。

*   供应商键链接到供应商维度表。供应商维表包含属性supplier_key 和supplier_type。

**注**- 由于Snowflake模式的标准化，减少了冗余，因此，它变得易于维护并节省存储空间。

## 事实星座图

*   事实星座有多个事实表。它也称为星系模式。

*   下图显示了两个事实表，即销售和运输。

![事实星座图](img/727cfd18eb2f202f13c98424766f972e.png)

*   销售事实表与星型模式中的销售事实表相同。

*   运输事实表有五个维度，即item_key、time_key、shipper_key、from_location、to_location。

*   运输事实表还包含两个度量，即销售美元和销售单位。

*   还可以在事实表之间共享维度表。例如，时间、项目和位置维度表在销售和运输事实表之间共享。

## 模式定义

多维模式是使用数据挖掘查询语言 (DMQL) 定义的。多维数据集定义和维度定义这两个原语可用于定义数据仓库和数据集市。

### 多维数据集定义的语法

```
define cube < cube_name > [ < dimension-list > }: < measure_list >

```

### 维度定义的语法

```
define dimension < dimension_name > as ( < attribute_or_dimension_list > )

```

### 星型模式定义

我们讨论的星型模式可以使用数据挖掘查询语言（DMQL）来定义，如下所示 -

```
define cube sales star [time, item, branch, location]:   

dollars sold = sum(sales in dollars), units sold = count(*)    	  

define dimension time as (time key, day, day of week, month, quarter, year)
define dimension item as (item key, item name, brand, type, supplier type)        	
define dimension branch as (branch key, branch name, branch type)              	
define dimension location as (location key, street, city, province or state, country)

```

### Snowflake模式定义

可以使用 DMQL 定义Snowflake模式，如下所示 -

```
define cube sales snowflake [time, item, branch, location]:

dollars sold = sum(sales in dollars), units sold = count(*)

define dimension time as (time key, day, day of week, month, quarter, year)
define dimension item as (item key, item name, brand, type, supplier (supplier key, supplier type))
define dimension branch as (branch key, branch name, branch type)
define dimension location as (location key, street, city (city key, city, province or state, country))

```

### 事实星座模式定义

事实星座模式可以使用 DMQL 定义，如下所示 -

```
define cube sales [time, item, branch, location]:

dollars sold = sum(sales in dollars), units sold = count(*)

define dimension time as (time key, day, day of week, month, quarter, year)
define dimension item as (item key, item name, brand, type, supplier type)
define dimension branch as (branch key, branch name, branch type)
define dimension location as (location key, street, city, province or state,country)
define cube shipping [time, item, shipper, from location, to location]:

dollars cost = sum(cost in dollars), units shipped = count(*)

define dimension time as time in cube sales
define dimension item as item in cube sales
define dimension shipper as (shipper key, shipper name, location as location in cube sales, shipper type)
define dimension from location as location in cube sales
define dimension to location as location in cube sales

```