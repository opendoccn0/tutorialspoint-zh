# 电力电子-性能参数

* * *

确定拓扑结构可以是单相或多相的不同转换器的性能参数非常重要。

## 假设

*   使用的设备是理想的，即它们没有任何损耗
*   该设备具有电阻负载

![性能参数](img/58bb9748ac969a58b08b8b3df5c18c8c.png)

### 负载上的直流电压

$$V_{DC}=\frac{1}{T} \int_{0}^{T}V_{L}\left ( t \right )dt$$

### 负载上的有效电压

$$V_{L}=\sqrt{\frac{1}{T}}\int_{0}^{T}V_{L}^{2}\left ( t \right )dt$$

### 构成因素

$$FF=\frac{V_{L}}{V_{DC}}$$

### 纹波系数

$$RF=\frac{\sqrt{V_{L}^{2}-V_{DC}^{2}}}{V_{DC}}=\sqrt{FF^{2}-1}$$

### 效率（整流系数）

$$\eta =\frac{P_{DC}}{P_{L}+P_{D}}$$

其中上述定义为 -

$P_{DC}=V_{DC}\times I_{DC}$

$P_{L}=V_{L}\times I_{L}$

$P_{D}=R_{D}\times I_{L}^{2}$($P_{D}$为整流器损耗，$R_{D}$为电阻)

$$\eta =\frac{V_{DC}I_{DC}}{\left ( V_{L}I_{L} \right )+\left ( R_{D}I_{L}^{2} \right )}=\frac{V_{DC}^{2}}{V_{L}^{2}}\times \frac{1}{1+\frac{R_{D}}{R_{L}}} $$

但是$R_{D}=0$

所以，

$$\eta =\left ( \frac{V_{DC}}{V_{L}} \right )^{2}=\left ( \frac{1}{FF}\right )^{2}$$

### 变压器利用率

$$TUF=\frac{P_{DC}}{VA \:变压器的额定值}=\frac{P_{DC}}{\frac{VA_{p}+VA_{s}} {2}}$$

VA [p]和 VA [s]是变压器的初级和次级额定功率。