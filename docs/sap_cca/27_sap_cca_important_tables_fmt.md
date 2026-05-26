# SAP CCA - 重要表格

## SAP CO 中的重要表

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `AUSP` | 特征值 | `MANDT` / `OBJEK` / `ATINN` / `ATZHL` / `MAFID` / `KLART` / `ADZHL` |
| `COBK` | CO 对象：文档标题 | `MANDT`/`KOKRS`/`BELNR` |
| `COEP` | CO 对象：行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPR` | CO 对象：活动类型的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPU` | CO 对象：SKF 的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEJT` | CO 对象：价格行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COSS` | CO 对象：行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSP` | CO 对象：SKF 的行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSB` | CO 对象：价格行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSS` | CO 对象：成本要素的控制数据 | `MANDT` / `OBJNR` / `GJAHR` / `KSTAR` / `HRKFT` |
| `CSKA` | 成本要素（数据取决于会计科目表） | `MANDT` / `KTOPL` / `KSTAR` |
| `CSKB` | 成本要素（数据取决于成本控制范围） | `MANDT` / `KOKRS` / `KSTAR` / `DATBI` |
| `CSKS` | 成本中心主数据 | `MANDT` / `KOKRS` / `KOSTL` / `DATBI` |
| `CSLA` | 活动大师 | `MANDT` / `KOKRS` / `LSTAR` / `DATBI` |
| `CSSK` | 成本中心/成本要素 | `MANDT` / `VERSN` / `KOKRS` / `GJAHR` / `KOSTL` / `KSTAR` |
| `CSSL` | 成本中心/活动类型 | `MANDT` / `KOKRS` / `KOSTL` / `LSTAR` / `GJAHR` |
| `TKA01` | 控制范围 | `MANDT` / `KOKRS` |
| `T001` | 公司代码 | `MANDT` / `BUKRS` |

## CO-OM (KACC) - 管理费用控制

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `COBK` | CO 对象：文档标题 | `MANDT`/`KOKRS`/`BELNR` |
| `COEP` | CO 对象：行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPR` | CO 对象：活动类型的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPU` | CO 对象：SKF 的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEJT` | CO 对象：价格行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COSS` | CO 对象：行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSP` | CO 对象：SKF 的行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSB` | CO 对象：价格行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSS` | CO 对象：成本要素的控制数据 | `MANDT` / `OBJNR` / `GJAHR` / `KSTAR` / `HRKFT` |
| `COBK` | CO 对象：活动类型的控制数据 | `MANDT` / `LEDNR` / `OBJNR` / `GJAHR` / `VERSN` |
| `COSS` | CO 对象：初步规划的控制数据 | `MANDT` / `LEDNR` / `OBJNR` / `GJAHR` / `WRTTP` / `VERSN` / `KSTAR` / `HRKFT` / `VRGNG` / `VBUND` / `PARGB` / `BEKNZ` / `TWAER` |
| `COSS` | CO 对象：统计关键数字的控制数据 | `MANDT` / `LEDNR` / `OBJNR` / `GJAHR` / `WRTTP` / `VERSN` / `STAGR` / `HRKFT` / `VRGNG` |
| `COSS` | CO 对象：二次规划的控制数据 | `MANDT` / `LEDNR` / `OBJNR` / `GJAHR` / `WRTTP` / `VERSN` / `KSTAR` / `HRKFT` / `VRGNG` / `PAROB` / `USPOB` / `BEKNZ` / `TWAER` |
| `CEPC` | 利润中心主数据表 | `MANDT` / `PRCTR` / `DATBI` / `KOKRS` |
| `CEPCT` | 利润中心主数据文本 | `MANDT` / `SPRAS` / `PRCTR` / `DATBI` / `KOKRS` |
| `CEPC_BUKRS` | 将利润中心分配给公司代码 | `MANDT`/`KOKRS`/`PRCTR`/`BUKRS` |
| `GLPCA` | EC-PCA：实际行项目 | `RCLNT` / `GL_SIRID` |
| `GLPCC` | EC-PCA：交易属性 | `MANDT`/`OBJNR` |
| `GLPCO` | EC-PCA：帐户分配元素的对象表 | `MANDT`/`OBJNR` |
| `GLPCP` | EC-PCA：计划行项目 | `RCLNT` / `GL_SIRID` |

## CO-OM-CEL (KKAL) - 成本要素会计（调节分类账）

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `COFI01` | 调节分类帐 `COFIT` 的对象表 | `MANDT`/`OBJNR` |
| `COFI02` | 调节账本的交易相关字段 | `MANDT`/`OBJNR` |
| `COFIP` | 调节分类账的单一计划项目 | `RCLNT` / `GL_SIRID` |
| `COFIS` | 调节分类账的实际行项目 | `RCLNT` / `GL_SIRID` |

## CO-OM-CCA - 成本中心会计（成本会计计划）

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `A132` | 每个成本中心的价格 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `VERSN` / `RESRC` / `KOSTL` / `DATBI` |
| `A136` | 每个控制区域的价格 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `VERSN` / `RESRC` / `DATBI` |
| `A137` | 每个国家/地区的价格 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `VERSN` / `RESRC` / `LAND1` / `REGIO` / `DATBI` |
| `A138` | 每个公司代码的价格 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `VERSN` / `RESRC` / `BUKRS` / `GSBER` / `DATBI` |
| `A139` | 每个利润中心的价格 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `VERSN` / `RESRC` / `PRCTR` / `DATBI` |
| `AUFK` | 订单主数据 | `MANDT`/`AUFNR` |
| `AUFL` | 实体表：订单布局 | `需求`/`布局` |
| `AUFK` | 订单主数据 | `MANDT`/`AUFNR` |

## CO-OM-OPA (KAUF) - 间接费用订单：成本会计订单

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `AUFK` | 订单主数据 | `MANDT`/`AUFNR` |
| `AUFL` | 实体表：订单布局 | `需求`/`布局` |
| `COBK` | CO 对象：文档标题 | `MANDT`/`KOKRS`/`BELNR` |
| `COEP` | CO 对象：行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPR` | CO 对象：活动类型的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEPU` | CO 对象：SKF 的行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COEJT` | CO 对象：价格行项目（按会计年度） | `MANDT` / `KOKRS` / `BELNR` / `BUZEI` / `PERBL` |
| `COSS` | CO 对象：行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSP` | CO 对象：SKF 的行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COSB` | CO 对象：价格行项目（按期间） | `MANDT`/`KOKRS`/`BELNR`/`BUZEI` |
| `COBRB` | 分配规则 结算规则 订单结算 | `MANDT`/`OBJNR`/`BUREG`/`LFDNR` |
| `COBRB` | 订单结算的结算规则 | `MANDT`/`OBJNR` |
| `AUSP` | 结算文件：接收方部分 | `MANDT`/`BELNR`/`LFDNR` |
| `AUAB` | 结算文件：分配规则 | `MANDT`/`BELNR`/`BUREG`/`LFDNR` |
| `AUNR` | 每个折旧范围的结算规则 | `MANDT` / `BELNR` / `LFDNR` / `AFABE` |
| `AUAK` | 结算单据抬头 | `MANDT`/`BELNR` |
| `AUAV` | 文件部分：待结算的 CO 对象 | `MANDT`/`BELNR`/`LFDNR` |
| `AUAU` | 文档部分：交易 | `MANDT`/`BELNR`/`LFDNR` |

## EC-PCA (KE1) - 利润中心会计

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `CEPC` | 利润中心主数据表 | `MANDT` / `PRCTR` / `DATBI` / `KOKRS` |
| `CEPCT` | 利润中心主数据文本 | `MANDT` / `SPRAS` / `PRCTR` / `DATBI` / `KOKRS` |
| `CEPC_BUKRS` | 将利润中心分配给公司代码 | `MANDT`/`KOKRS`/`PRCTR`/`BUKRS` |
| `GLPCA` | EC-PCA：实际行项目 | `RCLNT` / `GL_SIRID` |
| `GLPCC` | EC-PCA：交易属性 | `MANDT`/`OBJNR` |
| `GLPCO` | EC-PCA：帐户分配元素的对象表 | `MANDT`/`OBJNR` |
| `GLPCP` | EC-PCA：计划行项目 | `RCLNT` / `GL_SIRID` |

## EC-PCA BS (KE1C) - PCA 基本设置：利润中心会计的定制

| 表名 | 描述 | 关键字段 |
|---|---|---|
| `A141` | 取决于材料和接收者利润中心 | `MANDT` / `KAPPL` / `KSCHL` / `KOKRS` / `WERKS` / `MATNR` / `PPRCTR` / `DATBI` |
| `A142` | 取决于材料 | `MANDT` / `KAPPL` / `KSCHL` / `WERKS` / `MATNR` / `DATBI` |
| `A143` | 取决于材料组 | `MANDT` / `KAPPL` / `KSCHL` / `WERKS` / `MATKL` / `DATBI` |