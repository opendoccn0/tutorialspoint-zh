# SAP BODS - 概述

SAP BO Data Services 是一种 ETL 工具，用于数据集成、数据质量、数据分析和数据处理。它允许您集成、转换可信的数据到数据仓库系统以进行分析报告。

BO 数据服务由 UI 开发界面、元数据存储库、与源和目标系统的数据连接以及用于调度作业的管理控制台组成。

## 数据集成和数据管理

SAP BO Data Services 是一种数据集成和管理工具，由 `Data Integrator Job Server` 和 `Data Integrator Designer` 组成。

### 主要特征

*   您可以使用 `Data Integrator` 语言应用各种数据转换来应用复杂的数据转换并构建自定义功能。
*   `Data Integrator Designer` 用于在存储库中存储实时和批处理作业以及新项目。
*   `DI Designer` 还通过提供具有所有基本功能的中央存储库，为基于团队的 ETL 开发提供了一个选项。
*   `Data Integrator` 作业服务器负责处理使用 `DI Designer` 创建的作业。

## 网页管理员

系统管理员和数据库管理员使用 `Data Integrator Web` 管理员来维护数据服务中的存储库。数据服务包括元数据存储库、用于基于团队的开发的中央存储库、作业服务器和 Web 服务。

### `DI Web Administrator` 的主要功能

*   它用于调度、监视和执行批处理作业。
*   它用于配置以及启动和停止实时服务器。
*   它用于配置作业服务器、访问服务器和存储库的使用。
*   它用于配置适配器。
*   它用于配置和控制 `BO Data Services` 中的所有工具。

数据管理功能强调数据质量。它涉及数据清理、增强和合并数据，以在DW系统中获得正确的数据。