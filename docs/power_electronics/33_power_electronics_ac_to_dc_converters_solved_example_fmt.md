# 交流至直流转换器解决示例

单相交流电压转换器具有以下详细信息 -
开启时间 = 6 分钟，关闭时间 = 4 分钟，频率 = 50Hz，并且
电压源`V[o]` = 110V

计算如下。

### 触发角α

`解决方案`-

`$T=2\times \left ( T_{ON}+T_{OFF} \right )$` 但 `$f=50Hz,$` `$T=2\times \left ( 6+4 \right )=20mins$`

`$360^{\circ}=20分钟,$` `$1分钟=18^{\circ}$`

因此，`$T_{OFF}=4min$`

然后，

`$$\alpha =\frac{4}{0.1}\times 1.8=72^{\circ}$$`

### 电压输出

`解决方案`-

`$$V_{0}=\left ( V_{S}\times D \right ),\quad 其中 \quad D=\frac{T_{ON}}{T_{ON}+T_{OFF}}=\frac {6}{10}=0.6$$` `$T_{ON}=6min,\quad T_{OFF}=4 min,\quad V_{S}=110V$` `$V_{0}\left ( 电压输出\right )=V_{S}\times D=110\times 0.6=66V$`