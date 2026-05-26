# SAP FI 模块中的表

---

## 财务会计基础

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FBAS` | 财务会计“基础” | |
| `BKPF` | 会计凭证抬头 | `MANDT/BUKRS/BELNR/GJAHR` |
| `BSEG` | 会计凭证段 | `MANDT/BUKRS/BELNR/GJAHR/BUZEI` |
| `BSIP` | 双文档供应商验证索引 | `MANDT / BUKRS / LIFNR / WAERS / BLDAT / XBLNR / WRBTR / BELNR / GJAHR / BUZEI` |
| `BVORG` | 公司间过帐程序 | `MANDT/BVORG/BUKRS/GJAHR/BELNR` |
| `EBKPF` | 会计凭证标题（来自外部系统的文档） | `MANDT / GLSBK / BELNR / GJHAR / GLEBK` |
| `F0RUN` | 程序的运行日期 | `MANDT / PRGID` |
| `KLPA` | 客户/供应商链接 | `MANDT / NKULI / NBUKR / NKOAR / PNTYP / VKULI / VBUKR / VKOAR` |
| `KNB4` | 客户付款记录 | `MANDT/KUNNR/BUKRS` |
| `KNB5` | 客户主催款数据 | `MANDT / KUNNR / BUKRS / MABER` |
| `KNBK` | 客户主银行详细信息 | `MANDT / KUNNR / BANKS / BANKL / BANKN` |
| `KNC1` | 客户主交易数据 | `MANDT/KUNNR/BUKRS/GJHAR` |
| `KNC3` | 客户主数据特别总账交易数据 | `MANDT / KUNNR / BUKRS / GJAHR / SHBKZ` |
| `LFB5` | 供应商主催款数据 | `MANDT / LIFNR / BUKRS / MABER` |
| `LFBK` | 供应商主银行详细信息 | `MANDT / LIFNR / BANKS / BANKL / BANKN` |
| `LFC1` | 供应商主交易数据 | `MANDT/LIFNR/BUKRS/GJHAR` |
| `LFC3` | 供应商主特别总账交易数据 | `MANDT / LIFNR / BUKRS / GJHAR / SHBKZ` |
| `VBKPF` | 文档停放的文档标题 | `MANDT/AUSBK/BUKRS/BELNR/GJHAR` |
| `VUV` | 财务会计一般服务“基础” | |

## 总账会计

### FI-GL-GL 基本功能

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `KNB1` | 客户主数据（公司代码） | `MANDT/KUNNR/BUKRS` |
| `LFA1` | 供应商主（一般部分） | `MANDT/LIFNR` |
| `LFB1` | 供应商主（公司代码部分） | `MANDT/LIFNR/BUKRS` |
| `SKA1` | 总账科目主数据（科目表） | `MANDT/KTOPL/SAKNR` |
| `SKAT` | 总账科目主数据（会计科目表 - 说明） | `MANDT/SPRAS/KTOPL/SAKNR` |
| `T001M` | 被催款选择冻结的账户 | `MANDT / KOART / BUKRS / KONKO / MABER` |
| `MHNK` | 催款数据（科目分录） | `MANDT / LAUFD / LAUFI / KOART / BUKRS / KUNNR / LIFNR / CPDKY / SKNRZE / SMABER / SMAHSK / BUSAB` |

### FI-GL-GL 总账科目

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-GL-GL (FBS1)` | 总账会计：基本功能 - 总账科目 | |
| `SKAS` | 总账科目主数据（会计科目表 - 关键词列表） | `MANDT / SPRAS / KTOPL / SAKNR / SCHLW` |
| `SKB1` | 总账科目主数据（公司代码） | `MANDT/BUKRS/SAKNR` |

### FI-GL-GL R/3 定制

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-GL-GL (FBSC)` | 总账会计：基本功能 - 总账科目的 R/3 定制 | |
| `FIGLREP` | 总帐过帐报表的设置 | `MANDT` |
| `TSAKR` | 参考创建总账科目 | `MANDT/BUKRS/SAKNR` |

### FI-GL-GL 快速数据输入

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-GL-GL (FFE)` | 总账会计：基本功能 - 快速数据输入 | |
| `TKOMB` | 总账科目项目的科目分配模板 | `MANDT/KMNAM/KMZEI` |

## 应收帐款

### FI-AR-AR 基本功能

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-AR-AR (FBD)` | 应收帐款：基本功能 - 客户 | |
| `KNKA` | 客户主信用管理：中央数据 | `MANDT/KUNNR` |
| `KNKK` | 客户主信用管理：控制区域数据 | `MANDT / KUNNR / KKBER` |
| `KNKKF1` | 信用管理：金融机构状态数据 | `MANDT / LOGSYS / KUNNR / KKBER / REGUL` |
| `RFRR` | 会计数据 - 应收账款和应付账款信息系统 | `MANDT / RELID / SRTFD / SRTF2` |

## 银行会计

### FI-BL-PT 一般部分

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-BL-PT (BFIBL_CHECK_D)` | 银行会计：付款交易 – 一般部分 | |
| `PAYR` | 支付媒介文件 | `MANDT / ZBUKR / HBKID / HKTID / RZAWE / CHECT` |
| `PCEC` | 预编号支票 | `MANDT / ZBUKR / HBKID / HKTID / STAPL` |

### FI-BL-PT-AP 自动付款

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-BL-PT-AP (FMZA)` | 银行会计：付款交易 - 自动付款 | |
| `F111G` | 付款请求的付款程序的全局设置 | `MANDT` |
| `FDZA` | 付款请求中的现金管理行项目 | `MANDT/KEYNO` |
| `FAGU` | 付款请求 | `MANDT/KEYNO` |

## 资产会计

### FI-AA-AA 基本功能 - 主数据

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-AA-AA (AA)` | 资产会计：基本功能——主数据 | |
| `ANLA` | 资产类别：一般数据 | `MANDT / ANLKL` |
| `ANKP` | 资产类别：折旧图表上的 Fld Cont Dpndnt | `MANDT/ANLKL/AFAPL` |
| `ANKT` | 资产类别：描述 | `MANDT/SPRAS/ANLKL` |
| `ANKV` | 资产类别：保险类型 | `MANDT/ANLKL/VRSLFD` |
| `ANLZ` | 资产主记录部分 | `MANDT / BUKRS / ANLN1 / ANLN2` |
| `ANLB` | 折旧条款 | `MANDT / BUKRS / ANLN1 / ANLN2 / AFABE / BDATU` |
| `ANLT` | 资产文本 | `MANDT / SPRAS / BUKRS / ANLN1 / ANLN2` |

### 资产主记录扩展

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `ANLU` | 资产主记录用户字段 | .`包括MANDT/BUKRS/ANLN1/ANLN2` |
| `ANNLW` | 可保价值（取决于年份） | `MANDT / BUKRS / ANLN1 / ANLN2 / VRSLFD / GJAHR` |
| `ANLX` | 资产主记录部分 | `MANDT / BUKRS / ANLN1 / ANLN2` |
| `ANLZS` | 时间相关的资产配置 | `MANDT / BUKRS / ANLN1 / ANLN2 / BDATU` |

### FI-AA-AA 基本功能 - 主数据 2.0

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-AA-AA (AA2)` | 资产核算：基本功能——主数据2.0 | |
| `TANAR` | 资产类型 | `MANDT/ANLAR` |
| `TANT` | 资产类型文本 | `MANDT/SPRAS/ANLAR` |

### FI-AA-AA 资产会计

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-AA-AA (AB)` | 资产会计：基本功能——资产会计 | |
| `ANEK` | 文档标题资产过帐 | `MANDT / BUKRS / ANLN1 / ANLN2 / GJAHR / LNRAN` |
| `ANEP` | 资产行项目 | `MANDT / BUKRS / ANLN1 / ANLN2 / GJAHR / LNRAN / AFABE` |
| `ANEV` | 资产首付结算 | `MANDT / BUKRS / ANLN1 / ANLN2 / GJAHR / LNRANS` |
| `ANKB` | 资产类别：折旧范围 | `MANDT / ANLKL / AFAPL / AFABE / BDATU` |
| `ANLC` | 资产价值字段 | `MANDT / BUKRS / ANLN1 / ANLN2 / GJAHR / AFABE` |
| `ANLH` | 主要资产数量 | `MANDT/BUKRS/ANLN1` |
| `ANLP` | 资产定期价值 | `MANDT / BUKRS / GJAHR / PERAF / AFBNR / ANLN1 / ANLN2 / AFABER` |

## 特殊用途账本

### FI-SL-VSR 验证、替代和规则

| 表名 | 描述 | 主键字段 |
| :--- | :--- | :--- |
| `FI-SL-VSR (GVAL)` | 特殊用途账本：验证、替代和规则 | |
| `GB03` | 验证/替换用户 | 价值用户 |
| `GB92` | 替补 | `MANDT/SUBSTID` |
| `GB93` | 验证 | 强制/有效 |