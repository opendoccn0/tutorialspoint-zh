# 二端口参数转换

* * *

在上一章中，我们讨论了六种类型的二端口网络参数。现在，让我们将一组二端口网络参数转换为另一组二端口网络参数。这种转换称为二端口网络参数转换或简称**二端口参数转换**。

有时，很容易找到给定电网的一组参数。在这种情况下，我们可以将这些参数转换为所需的参数集，而不是直接计算这些参数，难度更大。

现在，让我们讨论一下两个端口参数的一些转换。

## 两个端口参数转换流程

按照以下步骤操作，同时将一组两个端口网络参数转换为另一组两个端口网络参数。

*   **步骤 1** - 根据所需参数写出两端口网络的方程。

*   **步骤 2** - 根据给定参数写出两端口网络的方程。

*   **步骤 3** - 重新排列步骤 2 的方程，使其与步骤 1 的方程相似。

*   **步骤 4** - 通过使步骤 1 和步骤 3 的相似方程相等，我们将根据给定参数获得所需的参数。我们可以用矩阵形式来表示这些参数。

### Z 参数到 Y 参数

在这里，我们必须用 Z 参数来表示 Y 参数。因此，在这种情况下，Y 参数是所需参数，Z 参数是给定参数。

**步骤 1** - 我们知道以下两个方程组，它代表**Y 参数**的两端口网络。

$$I_1 = Y_{11} V_1 + Y_{12} V_2$$

$$I_2 = Y_{21} V_1 + Y_{22} V_2$$

我们可以将上面两个方程用**矩阵**形式表示为

$\begin{bmatrix}I_1 \\I_2 \end{bmatrix} = \begin{bmatrix}Y_{11} & Y_{12} \\Y_{21} & Y_{22} \end{bmatrix} \begin{bmatrix }V_1 \\V_2 \end{bmatrix}$**公式 1**

**步骤 2** - 我们知道以下两个方程组，它代表**Z 参数**的两端口网络。

$$V_1 = Z_{11} I_1 + Z_{12} I_2$$

$$V_2 = Z_{21} I_1 + Z_{22} I_2$$

我们可以将上面两个方程用**矩阵**形式表示为

$$\begin{bmatrix}V_1 \\V_2 \end{bmatrix} = \begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix} \begin{ bmatrix}I_1 \\I_2 \end{bmatrix}$$

**步骤 3** - 我们可以将其修改为

$\begin{bmatrix}I_1 \\I_2 \end{bmatrix} = \begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix}^{-1 } \begin{bmatrix}V_1 \\V_2 \end{bmatrix}$**方程 2**

**步骤 4** - 通过等式 1 和等式 2，我们将得到

$$\begin{bmatrix}Y_{11} & Y_{12} \\Y_{21} & Y_{22} \end{bmatrix} = \begin{bmatrix}Z_{11} & Z_{12} \\Z_ {21} & Z_{22} \end{bmatrix}^{-1} $$

$$\Rightarrow \begin{bmatrix}Y_{11} & Y_{12} \\Y_{21} & Y_{22} \end{bmatrix} = \frac{\begin{bmatrix}Z_{22} & -Z_ {12} \\-Z_{21} & Z_{11} \end{bmatrix}}{\Delta Z}$$

在哪里，

$$\Delta Z = Z_{11} Z_{22} - Z_{12} Z_{21}$$

因此，只需**对 Z 参数矩阵 进行逆**操作，我们就可以得到 Y 参数矩阵。

### Z 参数到 T 参数

在这里，我们必须用 Z 参数来表示 T 参数。因此，在这种情况下，T 参数是所需参数，Z 参数是给定参数。

**步骤 1** - 我们知道，以下两个方程组，代表**T 参数**的两端口网络。

$$V_1 = A V_2 - B I_2$$

$$I_1 = C V_2 - D I_2$$

**步骤 2** - 我们知道以下两个方程组，它代表**Z 参数**的两端口网络。

$$V_1 = Z_{11} I_1 + Z_{12} I_2$$

$$V_2 = Z_{21} I_1 + Z_{22} I_2$$

**步骤 3** - 我们可以将上面的等式修改为

$$\右箭头 V_2 - Z_{22} I_2 = Z_{21} I_1$$

$$\Rightarrow I_1 = \lgroup \frac{1}{Z_{21}} \rgroup V_2 - \lgroup \frac{Z_{22}}{Z_{21}} \rgroup I_2$$

**步骤 4** - 上述方程的形式为 $I_1 = CV_2 - DI_2$。这里，

$$C = \frac{1}{Z_{21}}$$

$$D = \frac{Z_{22}}{Z_{21}}$$

**步骤 5** - 将步骤 3 的 $I_1$ 值替换为步骤 2 的 $V_1$ 方程。

$$V_1 = Z_{11} \lbrace \lgroup \frac {1}{Z_{12}} \rgroup V_2 - \lgroup \frac {Z_{22}}{Z_{21}} \rgroup I_2 \rbrace + Z_ {12} I_2$$

$$\Rightarrow V_1 = \lgroup \frac {Z_{11}}{Z_{21}} \rgroup V_2 - \lgroup \frac{Z_{11} Z_{22} - Z_{12} Z_{21}}{ Z_{21}} \rgroup I_2$$

**步骤 6** - 上述方程的形式为 $V_1 = AV_2 - BI_2$。这里，

$$A = \frac{Z_{11}}{Z_{21}}$$

$$B = \frac{Z_{11} Z_{22} - Z_{12} Z_{21}}{Z_{21}}$$

**步骤 7** - 因此，**T 参数矩阵**是

$$\begin{bmatrix}A & B \\C & D \end{bmatrix} = \begin{bmatrix}\frac{Z_{11}}{Z_{21}} & \frac{Z_{11}Z_{ 22} - Z_{12}Z_{21}}{Z_{21}} \\\frac{1}{Z_{21}} & \frac{Z_{22}}{Z_{21}} \end{bmatrix }$$

### Y 参数到 Z 参数

在这里，我们必须用 Y 参数来表示 Z 参数。因此，在这种情况下，Z 参数是所需参数，Y 参数是给定参数。

**步骤 1** - 我们知道，以下两端口网络的矩阵方程将 Z 参数视为

$\begin{bmatrix}V_1 \\V_2 \end{bmatrix} = \begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix} \begin{bmatrix }I_1 \\I_2 \end{bmatrix}$**公式 3**

**步骤 2** - 我们知道，以下两端口网络的矩阵方程将 Y 参数视为

$$\begin{bmatrix}I_1 \\I_2 \end{bmatrix} = \begin{bmatrix}Y_{11} & Y_{12} \\Y_{21} & Y_{22} \end{bmatrix} \begin{ bmatrix}V_1 \\V_2 \end{bmatrix}$$

**步骤 3** - 我们可以将其修改为

$\begin{bmatrix}V_1 \\V_2 \end{bmatrix} = \begin{bmatrix}Y_{11} & Y_{12} \\Y_{21} & Y_{22} \end{bmatrix}^{-1 } \begin{bmatrix}I_1 \\I_2 \end{bmatrix}$**方程 4**

**步骤 4** - 通过等式 3 和等式 4，我们将得到

$$\begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix} = \begin{bmatrix}Y_{11} & Y_{12} \\Y_ {21} & Y_{22} \end{bmatrix}^{-1}$$

$$\Rightarrow \begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix} = \frac{\begin{bmatrix}Y_{22} & - Y_ {12} \\- Y_{21} & Y_{11} \end{bmatrix}}{\Delta Y}$$

在哪里，

$$\Delta Y = Y_{11} Y_{22} - Y_{12} Y_{21}$$

因此，只需**对 Y 参数矩阵 进行逆**运算，我们就能得到 Z 参数矩阵。

### Y 参数到 T 参数

在这里，我们必须用 Y 参数来表示 T 参数。因此，在这种情况下，T 参数是期望参数，Y 参数是给定参数。

**步骤 1** - 我们知道，以下两个方程组，代表**T 参数**的两端口网络。

$$V_1 = A V_2 - B I_2$$

$$I_1 = C V_2 - D I_2$$

**步骤 2** - 我们知道以下关于 Y 参数的两端口网络的两个方程组。

$$I_1 = Y_{11} V_1 + Y_{12} V_2$$

$$I_2 = Y_{21} V_1 + Y_{22} V_2$$

**步骤 3** - 我们可以将上面的等式修改为

$$\右箭头 I_2 - Y_{22} V_2 = Y_{21} V_1$$

$$\Rightarrow V_1 = \lgroup \frac{- Y_{22}}{Y_{21}} \rgroup V_2 - \lgroup \frac{-1}{Y_{21}} \rgroup I_2$$

**步骤 4** - 上述方程的形式为 $V_1 = AV_2 - BI_2$。这里，

$$A = \frac{- Y_{22}}{Y_{21}}$$

$$B = \frac{-1}{Y_{21}}$$

**步骤 5** - 将步骤 3 的 $V_1$ 值替换为步骤 2 的 $I_1$ 方程。

$$I_1 = Y_{11} \lbrace \lgroup \frac{- Y_{22}}{Y_{21}} \rgroup V_2 - \lgroup \frac{-1}{Y_{21}} \rgroup I_2 \rbrace + Y_{12} V_2$$

$$\Rightarrow I_1 = \lgroup \frac {Y_{12} Y_{21} - Y_{11} Y_{22}}{Y_{21}} \rgroup V_2 - \lgroup \frac{- Y_{11}} {Y_{21}} \rgroup I_2$$

**步骤 6** - 上述方程的形式为 $I_1 = CV_2 - DI_2$。这里，

$$C = \frac {Y_{12} Y_{21} - Y_{11} Y_{22}}{Y_{21}}$$

$$D = \frac{- Y_{11}} {Y_{21}}$$

**步骤 7** - 因此，**T 参数矩阵**是

$$\begin{bmatrix}A & B \\C & D \end{bmatrix} = \begin{bmatrix}\frac{-Y_{22}}{Y_{21}} & \frac{-1}{Y_ {21}} \\\frac{Y_{12}Y_{21} - Y_{11}Y_{22}}{Y_{21}} & \frac{-Y_{11}}{Y_{21}} \结束{b矩阵}$$

### T 参数到 h 参数

在这里，我们必须用 T 参数来表示 h 参数。因此，在这种情况下，hparameters 是所需参数，T 参数是给定参数。

**步骤 1** - 我们知道，以下是两端口网络的**h 参数。**

$$h_{11} = \frac{V_1}{I_1}, \: 当 \: V_2 = 0$$

$$h_{12} = \frac{V_1}{V_2}, \: 当 \: I_1 = 0$$

$$h_{21} = \frac{I_2}{I_1}, \: 当 \: V_2 = 0$$

$$h_{22} = \frac{I_2}{V_2}, \: 当 \: I_1 = 0$$

**步骤 2** - 我们知道以下关于**T 参数的**两端口网络的两个方程组。

$V_1 = A V_2 - B I_2$**公式 5**

$I_1 = C V_2 - D I_2$**公式 6**

**步骤 3** - 将 $V_2 = 0$ 代入上述方程中，以找到两个 h 参数 $h_{11}$ 和 $h_{21}$。

$$\右箭头 V_1 = -B I_2$$

$$\右箭头 I_1 = -D I_2$$

将 $V_1$ 和 $I_1$ 值替换为 h 参数 $h_{11}$。

$$h_{11} = \frac{-B I_2}{-D I_2}$$

$$\Rightarrow h_{11} = \frac{B}{D}$$

将 $I_1$ 值替换为 h 参数 $h_{21}$。

$$h_{21} = \frac{I_2}{- D I_2}$$

$$\Rightarrow h_{21} = - \frac{1}{D}$$

**步骤 4** - 将 $I_1 = 0$ 代入步骤 2 的第二个方程中，以找到 h 参数 $h_{22}$。

$$0 = C V_2 - D I_2$$

$$\右箭头 C V_2 = D I_2$$

$$\Rightarrow \frac{I_2}{V_2} = \frac{C}{D}$$

$$\Rightarrow h_{22} = \frac{C}{D}$$

**步骤 5** - 将 $I_2 = \lgroup \frac{C}{D} \rgroup V_2$ 代入步骤 2 的第一个方程中，以找到 h 参数 $h_{12}$。

$$V_1 = A V_2 - B \lgroup \frac{C}{D} \rgroup V_2$$

$$\Rightarrow V_1 = \lgroup \frac{AD - BC}{D} \rgroup V_2$$

$$\Rightarrow \frac{V_1}{V_2} = \frac{AD - BC}{D}$$

$$\Rightarrow h_{12} = \frac{AD - BC}{D}$$

**步骤 6** - 因此，h 参数矩阵是

$$\begin{bmatrix}h_{11} & h_{12} \\h_{21} & h_{22} \end{bmatrix} = \begin{bmatrix}\frac{B}{D} & \frac{ AD - BC}{D} \\-\frac{1}{D} & \frac{C}{D} \end{bmatrix}$$

### h 参数到 Z 参数

在这里，我们必须用 h 参数来表示 Z 参数。因此，在这种情况下，Z 参数是所需参数，h 参数是给定参数。

**步骤 1** - 我们知道，以下关于**Z 参数**的两端口网络的两个方程组。

$$V_1 = Z_{11} I_1 + Z_{12} I_2$$

$$V_2 = Z_{21} I_1 + Z_{22} I_2$$

**步骤 2** - 我们知道，以下关于**h 参数**的二端口网络的两个方程组。

$$V_1 = h_{11} I_1 + h_{12} V_2$$

$$I_2 = h_{21} I_1 + h_{22} V_2$$

**步骤 3** - 我们可以将上面的等式修改为

$$\右箭头 I_2 - h_{21} I_1 = h_{22} V_2$$

$$\Rightarrow V_2 = \frac{I_2 - h_{21} I_1}{h_{22}}$$

$$\Rightarrow V_2 = \lgroup \frac{-h_{21}}{h_{22}} \rgroup I_1 + \lgroup \frac{1}{h_{22}} \rgroup I_2$$

上式的形式为$V_2 = Z_{21} I_1 + Z_{22} I_2。在这里，$

$$Z_{21} = \frac{-h_{21}}{h_{22}}$$

$$Z_{22} = \frac{1}{h_{22}}$$

**步骤 4** - 将 V [2]值代入步骤 2 的第一个方程中。

$$V_1 = h_{11} I_1 + h_{21} \lbrace \lgroup \frac{-h_{21}}{h_{22}} \rgroup I_1 + \lgroup \frac{1}{h_{22}} \rgroup I_2 \rbrace$$

$$\Rightarrow V_1 = \lgroup \frac{h_{11}h_{22} - h_{12}h_{21}}{h_{22}} \rgroup I_1 + \lgroup \frac{h_{12}}{ h_{22}} \rgroup I_2$$

上式的形式为$V_1 = Z_{11}I_1 + Z_{12}I_2$。这里，

$$Z_{11} = \frac{h_{11}h_{22} - h_{12}h_{21}}{h_{22}}$$

$$Z_{12} = \frac{h_{12}}{h_{22}}$$

**步骤 5** - 因此，Z 参数矩阵是

$$\begin{bmatrix}Z_{11} & Z_{12} \\Z_{21} & Z_{22} \end{bmatrix} = \begin{bmatrix}\frac{h_{11}h_{22} - h_{12}h_{21}}{h_{22}} & \frac{h_{12}}{h_{22}} \\\frac{-h_{21}}{h_{22}} & \frac {1}{h_{22}} \end{bmatrix}$$

这样，我们就可以将一组参数转换为另一组参数。