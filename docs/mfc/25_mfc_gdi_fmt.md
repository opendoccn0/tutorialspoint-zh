# MFC-GDI

***

Windows 提供了多种在设备上下文中使用的绘图工具。它提供了用于绘制线条的笔、用于填充内部的画笔以及用于绘制文本的字体。MFC 提供了与 Windows 中的绘图工具等效的图形对象类。

## 绘画

设备上下文是一种 Windows 数据结构，包含有关设备（例如显示器或打印机）的绘图属性的信息。所有绘图调用都是通过设备上下文对象进行的，该对象封装了用于绘制线条、形状和文本的 Windows API。

设备上下文允许在 Windows 中进行与设备无关的绘图。设备上下文可用于绘制到屏幕、打印机或图元文件。

`CDC`是`MFC`中绘制的最基本的类。`CDC`对象提供了执行基本绘图步骤的成员函数，以及用于处理与窗口客户区关联的显示上下文的成员。

# CDC 类成员函数

`AbortDoc`
终止当前的打印作业，擦除自上次调用 `StartDoc` 成员函数以来应用程序写入设备的所有内容。

`AbortPath`
关闭并丢弃设备上下文中的所有路径。

`AddMetaFileComment`
将注释从缓冲区复制到指定的增强格式图元文件中。

`AlphaBlend`
显示具有透明或半透明像素的位图。

`AngleArc`
绘制一条线段和一条圆弧，并将当前位置移动到圆弧的终点。

`Arc`
绘制椭圆弧。

`ArcTo`
绘制椭圆弧。该功能与 `Arc` 类似，只是更新当前位置。

`Attach`
将 Windows 设备上下文附加到此 `CDC` 对象。

`BeginPath`
在设备上下文中打开路径括号。

`BitBlt`
从指定的设备上下文复制位图。

`Chord`
绘制弦（由椭圆和线段的交点界定的闭合图形）。

`CloseFigure`
闭合路径中的开放图形。

`CreateCompatibleDC`
创建与另一个设备上下文兼容的内存设备上下文。您可以使用它在内存中准备图像。

`CreateDC`
为特定设备创建设备上下文。

`CreateIC`
为特定设备创建信息上下文。这提供了一种无需创建设备上下文即可快速获取设备信息的方法。

`DeleteDC`
删除与此 `CDC` 对象关联的 Windows 设备上下文。

`DeleteTempMap`
由 `CWinApp` 空闲时间处理程序调用，以删除由 `FromHandle` 创建的任何临时 `CDC` 对象。还分离设备上下文。

`Detach`
从此 `CDC` 对象分离 Windows 设备上下文。

`DPtoHIMETRIC`
将设备单位转换为 `HIMETRIC` 单位。

`DPtoLP`
将设备单位转换为逻辑单位。

`Draw3dRect`
绘制一个三维矩形。

`DrawDragRect`
拖动时擦除并重新绘制矩形。

`DrawEdge`
绘制矩形的边缘。

`DrawEscape`
访问无法通过图形设备接口 (GDI) 直接使用的视频显示绘图功能。

`DrawFocusRect`
以用于指示焦点的样式绘制一个矩形。

`DrawFrameControl`
绘制一个框架控件。

`DrawIcon`
绘制一个图标。

`DrawState`
显示图像并应用视觉效果来指示状态。

`DrawText`
在指定的矩形中绘制格式化文本。

`DrawTextEx`
使用附加格式在指定矩形中绘制格式化文本。

`Ellipse`
绘制一个椭圆。

`EndDoc`
结束由 `StartDoc` 成员函数启动的打印作业。

`EndPage`
通知设备驱动程序页面即将结束。

`EndPath`
关闭路径括号并将括号定义的路径选择到设备上下文中。

`EnumObjects`
枚举设备上下文中可用的笔和画笔。

`Escape`
允许应用程序通过 GDI 访问特定设备无法直接使用的功能。还允许访问 Windows 转义功能。应用程序发出的转义调用被翻译并发送到设备驱动程序。

`ExcludeClipRect`
创建一个由现有剪切区域减去指定矩形组成的新剪切区域。

`ExcludeUpdateRgn`
通过从剪切区域中排除窗口中的更新区域，防止在窗口的无效区域内进行绘制。

`ExtFloodFill`
用当前画笔填充一个区域。提供比 `FloodFill` 成员函数更大的灵活性。

`ExtTextOut`
使用当前选择的字体在矩形区域内写入字符串。

`FillPath`
关闭当前路径中所有打开的图形，并使用当前画笔和多边形填充模式填充路径的内部。

`FillRect`
使用特定的画笔填充给定的矩形。

`FillRgn`
使用指定画笔填充特定区域。

`FillSolidRect`
用纯色填充矩形。

`FlattenPath`
将所选路径中的任何曲线转换到当前设备上下文中，并将每条曲线转换为一系列直线。

`FloodFill`
用当前画笔填充一个区域。

`FrameRect`
围绕矩形绘制边框。

`FrameRgn`
使用画笔在特定区域周围绘制边框。

`FromHandle`
当给定设备上下文的句柄时，返回指向 `CDC` 对象的指针。如果 `CDC` 对象未附加到句柄，则会创建并附加临时 `CDC` 对象。

`GetArcDirection`
返回设备上下文的当前弧方向。

`GetAspectRatioFilter`
检索当前纵横比滤镜的设置。

`GetBkColor`
检索当前背景颜色。

`GetBkMode`
检索后台模式。

`GetBoundsRect`
返回指定设备上下文的当前累积边界矩形。

`GetBrushOrg`
检索当前画笔的原点。

`GetCharABCWidths`
检索当前字体给定范围内连续字符的宽度（以逻辑单位表示）。

`GetCharABCWidthsI`
从当前 TrueType 字体中检索指定范围内的连续字形索引的宽度（以逻辑单位表示）。

`GetCharacterPlacement`
检索字符串的各种类型的信息。

`GetCharWidth`
检索当前字体给定范围内连续字符的分数宽度。

`GetCharWidthI`
检索当前字体指定范围内连续字形索引的宽度（以逻辑坐标表示）。

`GetClipBox`
检索当前剪切边界周围最紧密的边界矩形的尺寸。

`GetColorAdjustment`
检索设备上下文的颜色调整值。

`GetCurrentBitmap`
返回指向当前选定的 `CBitmap` 对象的指针。

`GetCurrentBrush`
返回指向当前选定的 `CBrush` 对象的指针。

`GetCurrentFont`
返回指向当前选定的 `CFont` 对象的指针。

`GetCurrentPalette`
返回指向当前选定的 `CPalette` 对象的指针。

`GetCurrentPen`
返回指向当前选定的 `CPen` 对象的指针。

`GetCurrentPosition`
检索笔的当前位置（以逻辑坐标表示）。

`GetDCBrushColor`
检索当前画笔颜色。

`GetDCPenColor`
检索当前的笔颜色。

`GetDeviceCaps`
检索有关给定显示设备功能的指定类型的设备特定信息。

`GetFontData`
从可缩放字体文件中检索字体规格信息。通过指定字体文件中的偏移量和要返回的信息的长度来标识要检索的信息。

`GetFontLanguageInfo`
返回有关指定显示上下文的当前所选字体的信息。

`GetGlyphOutline`
检索当前字体中轮廓字符的轮廓曲线或位图。

`GetGraphicsMode`
检索指定设备上下文的当前图形模式。

`GetHalftoneBrush`
检索半色调画笔。

`GetKerningPairs`
检索当前在指定设备上下文中选择的字体的字符字距调整对。

`GetLayout`
检索设备上下文 (DC) 的布局。布局可以是从左到右（默认）或从右到左（镜像）。

`GetMapMode`
检索当前的映射模式。

`GetMiterLimit`
返回设备上下文的斜接限制。

`GetNearestColor`
检索与给定设备可以表示的指定逻辑颜色最接近的逻辑颜色。

`GetOutlineTextMetrics`
检索 TrueType 字体的字体规格信息。

`GetOutputCharWidth`
使用输出设备上下文从当前字体中检索连续字符组中各个字符的宽度。

`GetOutputTabTextExtent`
计算输出设备上下文上字符串的宽度和高度。

`GetOutputTextExtent`
使用当前字体计算输出设备上下文上文本行的宽度和高度以确定尺寸。

`GetOutputTextMetrics`
从输出设备上下文中检索当前字体的规格。

`GetPath`
检索定义在设备上下文中选择的路径中找到的直线端点和曲线控制点的坐标。

`GetPixel`
检索指定点处像素的 RGB 颜色值。

`GetPolyFillMode`
检索当前的多边形填充模式。

`GetROP2`
检索当前绘图模式。

`GetSafeHdc`
返回 `m_hDC`，输出设备上下文。

`GetStretchBltMode`
检索当前位图拉伸模式。

`GetTabbedTextExtent`
计算属性设备上下文上字符串的宽度和高度。

`GetTextAlign`
检索文本对齐标志。

`GetTextCharacterExtra`
检索字符间距量的当前设置。

`GetTextColor`
检索当前文本颜色。

`GetTextExtent`
使用当前字体计算属性设备上下文上文本行的宽度和高度以确定尺寸。

`GetTextExtentExPointI`
检索指定字符串中适合指定空间的字符数，并使用每个字符的文本范围填充数组。

`GetTextExtentPointI`
检索指定字形索引数组的宽度和高度。

`GetTextFace`
将当前字体的字体名称作为空终止字符串复制到缓冲区中。

`GetTextMetrics`
从属性设备上下文中检索当前字体的规格。

`GetViewportExt`
检索视口的 x 和 y 范围。

`GetViewportOrg`
检索视口原点的 x 和 y 坐标。

`GetWindow`
返回与显示设备上下文关联的窗口。

`GetWindowExt`
检索关联窗口的 x 和 y 范围。

`GetWindowOrg`
检索关联窗口原点的 x 和 y 坐标。

`GetWorldTransform`
检索当前世界空间到页面空间的转换。

`GradientFill`
用渐变颜色填充矩形和三角形结构。

`GrayString`
在给定位置绘制暗淡（灰色）文本。

`HIMETRICtoDP`
将 `HIMETRIC` 单位转换为设备单位。

`HIMETRICtoLP`
将 `HIMETRIC` 单位转换为逻辑单位。

`IntersectClipRect`
通过形成当前区域和矩形的交集来创建新的剪切区域。

`InvertRect`
反转矩形的内容。

`InvertRgn`
反转区域中的颜色。

`IsPrinting`
确定设备上下文是否用于打印。

`LineTo`
从当前位置到（但不包括）点绘制一条线。

`LPtoDP`
将逻辑单元转换为设备单元。

`LPtoHIMETRIC`
将逻辑单位转换为 `HIMETRIC` 单位。

`MaskBlt`
使用给定的蒙版和光栅操作组合源位图和目标位图的颜色数据。

`ModifyWorldTransform`
使用指定模式更改设备上下文的世界变换。

`MoveTo`
移动当前位置。

`OffsetClipRgn`
移动给定设备的剪切区域。

`OffsetViewportOrg`
修改相对于当前视口原点坐标的视口原点。

`OffsetWindowOrg`
修改相对于当前窗口原点坐标的窗口原点。

`PaintRgn`
使用选定的画笔填充区域。

`PatBlt`
创建位模式。

`Pie`
绘制一个饼形楔形。

`PlayMetaFile`
在给定设备上播放指定图元文件的内容。`PlayMetaFile` 的增强版本显示存储在给定增强格式图元文件中的图片。图元文件可以播放任意多次。

`PlgBlt`
将颜色数据位从源设备上下文中的指定矩形执行位块传输到给定设备上下文中的指定平行四边形。

`PolyBezier`
绘制一条或多条 Bzier 样条线。当前位置既未使用也未更新。

`PolyBezierTo`
绘制一个或多个 Bzier 样条线，并将当前位置移动到最后一个 Bzier 样条线的终点。

`PolyDraw`
绘制一组线段和 Bzier 样条线。该函数更新当前位置。

`Polygon`
绘制由通过线连接的两个或多个点（顶点）组成的多边形。

`Polyline`
绘制一组连接指定点的线段。

`PolylineTo`
绘制一条或多条直线并将当前位置移动到最后一条线的终点。

`PolyPolygon`
创建两个或多个使用当前多边形填充模式填充的多边形。多边形可以是不相交的，也可以是重叠的。

`PolyPolyline`
绘制多个系列的连接线段。该函数既不使用也不更新当前位置。

`PtVisible`
指定给定点是否在剪切区域内。

`RealizePalette`
将当前逻辑调色板中的调色板条目映射到系统调色板。

`Rectangle`
使用当前笔绘制一个矩形并使用当前画笔填充它。

`RectVisible`
确定给定矩形的任何部分是否位于剪切区域内。

`ReleaseAttribDC`
释放 `m_hAttribDC`，属性设备上下文。

`ReleaseOutputDC`
释放 `m_hDC`，输出设备上下文。

`ResetDC`
更新 `m_hAttribDC` 设备上下文。

`RestoreDC`
将设备上下文恢复到使用 `SaveDC` 保存的先前状态。

`RoundRect`
使用当前笔绘制一个圆角矩形并使用当前画笔进行填充。

`SaveDC`
保存设备上下文的当前状态。

`ScaleViewportExt`
修改相对于当前值的视口范围。

`ScaleWindowExt`
修改相对于当前值的窗口范围。

`ScrollDC`
水平和垂直滚动位矩形。

`SelectClipPath`
选择当前路径作为设备上下文的剪切区域，使用指定的模式将新区域与任何现有剪切区域组合。

`SelectClipRgn`
使用指定模式将给定区域与当前剪切区域组合。

`SelectObject`
选择 GDI 绘图对象，例如笔。

`SelectPalette`
选择逻辑调色板。

`SelectStockObject`
选择 Windows 提供的预定义笔、画笔或字体之一。

`SetAbortProc`
设置程序员提供的回调函数，Windows 在必须中止打印作业时调用该函数。

`SetArcDirection`
设置用于圆弧和矩形函数的绘图方向。

`SetAttribDC`
设置 `m_hAttribDC`，属性设备上下文。

`SetBkColor`
设置当前背景颜色。

`SetBkMode`
设置背景模式。

`SetBoundsRect`
控制指定设备上下文的边界矩形信息的累积。

`SetBrushOrg`
指定设备上下文中选择的下一个画笔的原点。

`SetColorAdjustment`
使用指定的值设置设备上下文的颜色调整值。

`SetDCBrushColor`
设置当前画笔颜色。

`SetDCPenColor`
设置当前画笔颜色。

`SetGraphicsMode`
设置指定设备上下文的当前图形模式。

`SetLayout`
更改设备上下文 (DC) 的布局。

`SetMapMode`
设置当前映射模式。

`SetMapperFlags`
更改字体映射器将逻辑字体映射到物理字体时使用的算法。

`SetMiterLimit`
设置设备上下文的斜接长度限制。

`SetOutputDC`
设置 `m_hDC`，输出设备上下文。

`SetPixel`
将指定点处的像素设置为指定颜色的最接近值。

`SetPixelV`
将指定坐标处的像素设置为指定颜色的最接近值。`SetPixelV` 比 `SetPixel` 更快，因为它不需要返回实际绘制的点的颜色值。

`SetPolyFillMode`
设置多边形填充模式。

`SetROP2`
设置当前绘图模式。

`SetStretchBltMode`
设置位图拉伸模式。

`SetTextAlign`
设置文本对齐标志。

`SetTextCharacterExtra`
设置字符间距量。

`SetTextColor`
设置文本颜色。

`SetTextJustification`
向字符串中的分隔符添加空格。

`SetViewportExt`
设置视口的 x 和 y 范围。

`SetViewportOrg`
设置视口原点。

`SetWindowExt`
设置关联窗口的 x 和 y 范围。

`SetWindowOrg`
设置设备上下文的窗口原点。

`SetWorldTransform`
将当前世界空间设置为页面空间转换。

`StartDoc`
通知设备驱动程序新的打印作业正在开始。

`StartPage`
通知设备驱动程序新页面正在开始。

`StretchBlt`
将位图从源矩形和设备移动到目标矩形，并根据需要拉伸或压缩位图以适合目标矩形的尺寸。

`StrokeAndFillPath`
关闭路径中所有打开的图形，使用当前笔绘制路径轮廓，并使用当前画笔填充其内部。

`StrokePath`
使用当前笔渲染指定路径。

`TabbedTextOut`
在指定位置写入字符串，将制表符扩展为制表符停止位置数组中指定的值。

`TextOut`
使用当前选择的字体在指定位置写入字符串。

`TransparentBlt`
将颜色数据的位块从指定的源设备上下文传输到目标设备上下文，在传输中呈现指定的颜色透明。

`UpdateColors`
通过将客户区中的当前颜色逐个像素地与系统调色板进行匹配来更新设备上下文的客户区。

`WidenPath`
将当前路径重新定义为如果使用当前在设备上下文中选择的笔描画路径时将要绘制的区域。

## 线路

步骤 1 - 让我们通过创建一个名为`MFCGDIDemo`的新的基于 MFC 的单文档项目来研究一个简单的示例。

![线路](img/8753fd66ba33cf9482cd213f47e8f2e1.png)

步骤 2 - 创建项目后，转到解决方案资源管理器并双击源文件文件夹下的`MFCGDIDemoView.cpp`文件。

步骤 3 - 在`CMFCGDIDemoView::OnDraw()`方法中绘制线条，如下所示。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->MoveTo(95, 125);
   pDC->LineTo(230, 125);
   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

步骤 4 - 运行此应用程序。您将看到以下输出。

![线路](img/26d5c60377fc1240042fb7d7fab79402.png)

步骤 5 - `CDC::MoveTo()` 方法用于设置行的起始位置。

当使用`LineTo()`时，程序从`MoveTo()`点开始到`LineTo()`端。

在 `LineTo()` 之后，如果不调用 `MoveTo()`，并使用其他点值再次调用 `LineTo()`，程序将从前一个 `LineTo()` 点到新的 `LineTo()` 点绘制一条线。

步骤 6 - 要绘制不同的线条，您可以使用此属性，如以下代码所示。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) { 
   pDC->MoveTo(95, 125);
   pDC->LineTo(230, 125);
   pDC->LineTo(230, 225);
   pDC->LineTo(95, 325);
   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here 
}
```

步骤 7 - 运行此应用程序。您将看到以下输出。

![线路](img/57902d2a36829699855491c54a10fbd4.png)

## 折线

折线是一系列连接的线。这些线存储在 `POINT` 或 `CPoint` 值的数组中。要绘制折线，请使用 `CDC::Polyline()` 方法。要绘制折线，至少需要两个点。如果定义两个以上的点，则第一个点之后的每条线都会从前一个点到下一个点绘制，直到包含所有点。

步骤 1 - 让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   CPoint Pt[7];
   Pt[0] = CPoint(20, 150);
   Pt[1] = CPoint(180, 150);
   Pt[2] = CPoint(180, 20);
   pDC−Polyline(Pt, 3);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

步骤 2 - 当您运行此应用程序时，您将看到以下输出。

![折线](img/6909cc4ac0098c5222400d840ed525f8.png)

## 矩形

矩形是由四个边组成四个直角的几何图形。与线条一样，要绘制矩形，您必须定义它的起点和终点。要绘制矩形，可以使用 `CDC::Rectangle()` 方法。

步骤 1 - 让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->Rectangle(15, 15, 250, 160);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

步骤 2 - 当您运行此应用程序时，您将看到以下输出。

![矩形](img/7f3fff444f139a4bc3cf841020dd4cd3.png)

## 正方形

正方形是由四个边组成四个直角的几何图形，但每条边的长度必须相等。

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->Rectangle(15, 15, 250, 250);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

当您运行此应用程序时，您将看到以下输出。

![正方形](img/1b445ec434557bb15b58dfd35f44077d.png)

## 馅饼

饼图是椭圆的一部分，由两条线界定，每条线从椭圆的中心延伸到一侧。要绘制饼图，您可以使用 `CDC::Pie()` 方法，如下所示 -

`BOOL Pie(int x1, int y1, int x2, int y2, int x3, int y3, int x4, int y4);`

*   (x1, y1) 点确定代表饼图的椭圆所在矩形的左上角。(x2, y2) 点是矩形的右下角。

![馅饼](img/4b0db80c3a03220569044bcf47b193be.png)

*   (x3, y3) 点指定饼图默认逆时针方向的起始角。
*   (x4, y4) 点指定饼图的终点。

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->Pie(40, 20, 226, 144, 155, 32, 202, 115);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

步骤 2 - 当您运行此应用程序时，您将看到以下输出。

![馅饼](img/e32a0079ed39788ab4c6c410694fe899.png)

## 弧线

圆弧是椭圆的一部分或一段，这意味着圆弧是不完整的椭圆。要绘制圆弧，可以使用 `CDC::Arc()` 方法。

`BOOL Arc(int x1, int y1, int x2, int y2, int x3, int y3, int x4, int y4);`

![弧线](img/60651abb22f903e82c51dcd12340998f.png)

`CDC` 类配备有 `SetArcDirection()` 方法。

这是语法 -

```
int SetArcDirection(int nArcDirection)
```

| 值 | 描述 |
| :--- | :--- |
| `AD_CLOCKWISE` | 该图是顺时针绘制的 |
| `AD_COUNTERCLOCKWISE` | 该图是逆时针绘制的 |

步骤 1 - 让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->SetArcDirection(AD_COUNTERCLOCKWISE);
   pDC->Arc(20, 20, 226, 144, 202, 115, 105, 32);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

步骤 2 - 当您运行此应用程序时，您将看到以下输出。

![弧线](img/f2d6adc4b01f7db8dc34fbb101b26446.png)

## 弦

到目前为止，我们绘制的弧被认为是开放图形，因为它们是由一条有起点和终点的线组成的（与没有起点和终点的圆形或矩形不同）。弦是两端由直线连接的弧。

![弦](img/195a57fba0deb3a4f47fd0fedf3ec3d8.png)

要绘制弦，可以使用 `CDC::Chord()` 方法。

`BOOL Chord(int x1, int y1, int x2, int y2, int x3, int y3, int x4, int y4);`

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   pDC->SetArcDirection(AD_CLOCKWISE);
   pDC->Chord(20, 20, 226, 144, 202, 115, 105, 32);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

当您运行上述应用程序时，您将看到以下输出。

![弦](img/7345b9c9b4b36454d56f12f4e7e209e1.png)

本例中的圆弧方向设置为顺时针方向。

## 颜色

色彩是增强物体外观美感的最基本物体之一。颜色是一种非空间对象，添加到对象中以修改其某些视觉方面。MFC 库与 Win32 API 相结合，提供了各种操作，可用于充分利用颜色的各个方面。

`RGB` 宏的行为类似于函数，允许您传递以逗号分隔的三个数值。每个值必须介于 0 和 255 之间，如以下代码所示。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   COLORREF color = RGB(239, 15, 225);
}
```

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   COLORREF color = RGB(239, 15, 225);
   pDC->SetTextColor(color);
   pDC->TextOut(100, 80, L"MFC GDI Tutorial", 16);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

当您运行此应用程序时，您将看到以下输出。

![颜色](img/4dbe7a23515a4b4c254c95e62c895a60.png)

## 字体

`CFont` 封装了 Windows 图形设备接口 (GDI) 字体并提供了用于操作字体的成员函数。要使用 `CFont` 对象，请构造一个 `CFont` 对象并向其附加 Windows 字体，然后使用该对象的成员函数来操作该字体。

| 方法 | 名称和描述 |
| :--- | :--- |
| `CreateFont` | 初始化具有指定特征的 `CFont`。 |
| `CreateFontIndirect` | 使用 `LOGFONT` 结构中给定的特征初始化 `CFont` 对象。 |
| `CreatePointFont` | 使用指定的高度（以十分之一磅为单位）和字体初始化 `CFont`。 |
| `CreatePointFontIndirect` | 与 `CreateFontIndirect` 相同，只是字体高度以十分之一点而不是逻辑单位来测量。 |
| `FromHandle` | 当给定 Windows `HFONT` 时，返回指向 `CFont` 对象的指针。 |
| `GetLogFont` | 用有关附加到 `CFont` 对象的逻辑字体的信息填充 `LOGFONT`。 |

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   CFont font;
   font.CreatePointFont(920, L"Garamond");
   CFont *pFont = pDC->SelectObject(&font);
   COLORREF color = RGB(239, 15, 225);
   pDC->SetTextColor(color);
   pDC->TextOut(100, 80, L"MFC GDI Tutorial", 16);
   pDC->SelectObject(pFont);
   font.DeleteObject();

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
   return;

   // TODO: add draw code for native data here
}
```

当您运行上述应用程序时，您将看到以下输出。

![字体](img/2a79ebc0f42d94d870c668d5c697d369.png)

## 钢笔

笔是一种用于在设备上下文上绘制直线和曲线的工具。在图形编程中，笔还用于绘制矩形或多边形等几何闭合形状的边界。Microsoft Windows 考虑两种类型的笔——装饰笔和几何笔。

当笔只能用于绘制固定宽度（小于或等于 1 像素）的简单线条时，该笔被称为装饰笔。当一支笔可以呈现不同的宽度和不同的末端时，它就是几何的。MFC 提供了一个类 `CPen`，它封装了 Windows 图形设备接口 (GDI) 笔。

| 方法 | 名称和描述 |
| :--- | :--- |
| `CreatePen` | 创建具有指定样式、宽度和画笔属性的逻辑化妆笔或几何笔，并将其附加到 `CPen` 对象。 |
| `CreatePenIndirect` | 使用 `LOGPEN` 结构中给定的样式、宽度和颜色创建画笔，并将其附加到 `CPen` 对象。 |
| `FromHandle` | 当给定 Windows `HPEN` 时，返回指向 `CPen` 对象的指针。 |
| `GetExtLogPen` | 获取 `EXTLOGPEN` 底层结构。 |
| `GetLogPen` | 获取 `LOGPEN` 底层结构。 |

| 样式常量 | 名称和描述 |
| :--- | :--- |
| `PS_SOLID` | 连续的实线。 |
| `PS_DASH` | 一条连续的线，中间有虚线中断。 |
| `PS_DOT` | 一条线，每隔一个像素就有一个点中断。 |
| `PS_DASHDOT` | 交替的虚点和点点的组合。 |
| `PS_DASHDOTDOT` | 破折号和双点中断的组合。 |
| `PS_NULL` | 无可见线。 |
| `PS_INSIDEFRAME` | 在闭合形状的边界内部绘制的线。 |

让我们看一个简单的例子。

```
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   CPen pen;
   pen.CreatePen(PS_DASHDOTDOT, 1, RGB(160, 75, 90));
   pDC->SelectObject(&pen);
   pDC->Rectangle(25, 35, 250, 125);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

当您运行上述应用程序时，您将看到以下输出。

![钢笔](img/5581e27589c0b44dc012c1f31b1c8602.png)

## 刷子

画笔是一种绘图工具，用于填充封闭形状或线条内部。画笔的行为就像拿起一桶油漆并将其倒在某个地方。MFC 提供了一个`CBrush`类，它封装了Windows 图形设备接口(GDI) 画笔。

| 序号 | 名称和描述 |
| :--- | :--- |
| 1 | **间接创建画笔** 使用`LOGBRUSH`结构中指定的样式、颜色和图案初始化画笔。 |
| 2 | `CreateDIBPatternBrush` 使用设备无关位图(DIB)指定的图案初始化画笔。 |
| 3 | `CreateHatchBrush` 使用指定的阴影图案和颜色初始化画笔。 |
| 4 | `CreatePatternBrush` 使用位图指定的图案初始化画笔。 |
| 5 | `CreateSolidBrush` 使用指定的纯色初始化画笔。 |
| 6 | `CreateSysColorBrush` 创建一个默认系统颜色的画笔。 |
| 7 | `FromHandle` 当给定一个Windows `HBRUSH`对象的句柄时，返回指向`CBrush`对象的指针。 |
| 8 | `GetLogBrush` 获取一个`LOGBRUSH`结构。 |

让我们看一个简单的例子。

```cpp
void CMFCGDIDemoView::OnDraw(CDC* pDC) {
   CBrush brush(RGB(100, 150, 200));
   CBrush *pBrush = pDC->SelectObject(&brush);
   pDC->Rectangle(25, 35, 250, 125);
   pDC->SelectObject(pBrush);

   CMFCGDIDemoDoc* pDoc = GetDocument();
   ASSERT_VALID(pDoc);
   if (!pDoc)
      return;

   // TODO: add draw code for native data here
}
```

当您运行此应用程序时，您将看到以下输出。

![刷子](img/8e96e695ed543f11c48c34fc976ec880.png)