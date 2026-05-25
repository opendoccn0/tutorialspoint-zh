# Arduino - 温度传感器

***

温度传感器`LM35`系列是精密集成电路温度器件，其输出电压与摄氏度温度成线性比例。

`LM35`器件比以开尔文校准的线性温度传感器具有优势，因为用户不需要从输出中减去大的恒定电压来获得方便的摄氏度缩放。`LM35`器件不需要任何外部校准或微调，即可在室温下提供 ±1/4°C 的典型精度，并在 −55°C 至 150°C 的整个温度范围内提供 ±3/4°C 的典型精度。

![LM35装置](img/a98a313c025449a1c774beb2f83c7632.png)

## 技术规格

*   直接以摄氏度（Centigrade）校准
*   线性 + 10mV/°C 比例因子
*   0.5°C 确保精度（25°C 时）
*   额定工作温度范围为 −55°C 至 150°C
*   适合远程应用

## 所需组件

您将需要以下组件：

*   1 × 面包板
*   1 × Arduino Uno R3
*   1 × `LM35`传感器

## 程序

按照电路图并将组件连接到面包板上，如下图所示。

![温度传感器电路连接](img/26014b1c432941a937f914010338d9a9.png)

## 草图

在计算机上打开 Arduino IDE 软件。使用 Arduino 语言进行编码将控制您的电路。单击“新建”打开一个新的草图文件。

![草图](img/120fca9ed5afad0e7f779417f4f01fb5.png)

## Arduino代码

```
float temp;
int tempPin = 0;

void setup() {
   Serial.begin(9600);
}

void loop() {
   temp = analogRead(tempPin);
   // read analog volt from sensor and save to variable temp
   temp = temp * 0.48828125;
   // convert the analog volt to its temperature equivalent
   Serial.print("TEMPERATURE = ");
   Serial.print(temp); // display temperature value
   Serial.print("*C");
   Serial.println();
   delay(1000); // update sensor reading each one second
}
```

## 注意事项

`LM35`传感器具有三个端子 - `V[s]`、`V[out]`和`GND`。我们将按如下方式连接传感器：

*   将Arduino板上的`+V`连接到`+5v`。
*   将`V[out]`连接到Arduino板上的`Analog0`或`A0`。
*   将`GND`与Arduino上的`GND`连接。

模数转换器（`ADC`）根据公式`ADC值 = 样本 * 1024 / 参考电压(+5v)`将模拟值转换为数字近似值。因此，使用`+5`伏参考电压时，数字近似值将等于`输入电压 * 205`。

## 结果

您将在串行端口监视器上看到每秒更新的温度显示。