# SAP APO - 数据集市、Infocubes 和 Dp

在 SAP Advanced Planning and Optimization 中，每个数据集市都包含 InfoCube，用于存储实际数据和旧计划数据。在 SAP BW 等数据仓库中，数据集市包含数据仓库中数据的子集。

管理工作台用于设置数据集市并从源系统加载 InfoCube 中的数据。APO Workbench 还可用于将数据从 APO 加载到 BW 系统中。

## 创建用于需求规划的信息立方体

您可以手动创建 InfoCube 以在需求计划流程中使用。转至数据仓库工作台 → 导航至数据目标。您必须选择之前创建的 InfoArea，然后选择 `Create InfoCube`

![创建信息立方体](img/22058379c88dc4bf2258bd1a1ecdabcf.png)

![信息提供者](img/3a46cd9c235cfce4c21f717a7f74333c.png)

接下来，输入 InfoCube 的名称以及要创建的 InfoCube 的描述和类型。

**注意** - 创建 InfoCube 时，您必须选择 BW 系统，并且无法创建 APO InfoCube。

![编辑信息立方体](img/9f0037a422e02ae2938c59352cce39ae.png)

接下来，从模板中选择要包含在 InfoCube 中的特征，并使用“`传输字段`”按钮将其复制到 InfoCube。转至维度定义一个维度，然后使用“`分配`”将特征分配给维度。

![数据包](img/570f857ac17b8ec5678aa62bea6a02ee.png)

您还可以通过单击“`关键指标`”文件夹来添加要包含到 InfoCube 中的关键指标。单击屏幕顶部的“`激活`”按钮。

![需求规划信息立方体](img/5aa8b49ba6fcdad68c4b105d991b5e8f.png)