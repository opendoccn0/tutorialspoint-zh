# 高级 Excel - 工程函数

Excel 工程函数执行最常用的工程计算，其中许多计算与贝塞尔函数、复数或不同基数之间的转换相关。

## 工程功能列表

下表列出了所有工程功能 -

| 编号 | 功能及说明 |
| --- | --- |
| 1 | [`BESSELI`](/advanced_excel_functions/advanced_excel_engineering_besseli_function.htm)返回修改后的贝塞尔函数 In(x) |
| 2 | [`BESSELJ`](/advanced_excel_functions/advanced_excel_engineering_besselj_function.htm)返回贝塞尔函数 Jn(x) |
| 3 | [`BESSELK`](/advanced_excel_functions/advanced_excel_engineering_besselk_function.htm)返回修正贝塞尔函数 Kn(x) |
| 4 | [`BESSELY`](/advanced_excel_functions/advanced_excel_engineering_bessely_function.htm)返回贝塞尔函数 Yn(x) |
| 5 | [`BIN2DEC`](/advanced_excel_functions/advanced_excel_engineering_bin2dec_function.htm)将二进制数转换为十进制数 |
| 6 | [`BIN2HEX`](/advanced_excel_functions/advanced_excel_engineering_bin2hex_function.htm)将二进制数转换为十六进制数 |
| 7 | [`BIN2OCT`](/advanced_excel_functions/advanced_excel_engineering_bin2oct_function.htm)将二进制数转换为八进制数 |
| 8 | [`BITAND`](/advanced_excel_functions/advanced_excel_engineering_bitand_function.htm)返回两个数字的“按位与” |
| 9 | [`BITLSHIFT`](/advanced_excel_functions/advanced_excel_engineering_bitlshift_function.htm)返回左移 shift_amount 位的数值 |
| 10 | [`BITOR`](/advanced_excel_functions/advanced_excel_engineering_bitor_function.htm)返回 2 个数字的按位或运算 |
| 11 | [`BITRSHIFT`](/advanced_excel_functions/advanced_excel_engineering_bitrshift_function.htm)返回右移 shift_amount 位的数值 |
| 12 | [`BITXOR`](/advanced_excel_functions/advanced_excel_engineering_bitxor_function.htm)返回两个数字的按位“异或” |
| 13 | [`COMPLEX`](/advanced_excel_functions/advanced_excel_engineering_complex_function.htm)将实数和虚数系数转换为复数 |
| 14 | [`CONVERT`](/advanced_excel_functions/advanced_excel_engineering_convert_function.htm)将数字从一种测量系统转换为另一种测量系统 |
| 15 | [`DEC2BIN`](/advanced_excel_functions/advanced_excel_engineering_dec2bin_function.htm)将十进制数转换为二进制数 |
| 16 | [`DEC2HEX`](/advanced_excel_functions/advanced_excel_engineering_dec2hex_function.htm)将十进制数转换为十六进制数 |
| 17 | [`DEC2OCT`](/advanced_excel_functions/advanced_excel_engineering_dec2oct_function.htm)将十进制数转换为八进制数 |
| 18 | [`DELTA`](/advanced_excel_functions/advanced_excel_engineering_delta_function.htm)测试两个值是否相等 |
| 19 | [`ERF`](/advanced_excel_functions/advanced_excel_engineering_erf_function.htm)返回错误函数 |
| 20 | [`ERF.PRECISE`](/advanced_excel_functions/advanced_excel_engineering_erfprecise_function.htm)返回错误函数 |
| 21 | [`ERFC`](/advanced_excel_functions/advanced_excel_engineering_erfc_function.htm)返回互补误差函数 |
| 22 | [`ERFC.PRECISE`](/advanced_excel_functions/advanced_excel_engineering_erfcprecise_function.htm)返回互补误差函数 |
| 23 | [`GESTEP`](/advanced_excel_functions/advanced_excel_engineering_gestep_function.htm)测试数字是否大于阈值 |
| 24 | [`HEX2BIN`](/advanced_excel_functions/advanced_excel_engineering_hex2bin_function.htm)将十六进制数转换为二进制数 |
| 25 | [`HEX2DEC`](/advanced_excel_functions/advanced_excel_engineering_hex2dec_function.htm)将十六进制数转换为十进制数 |
| 26 | [`HEX2OCT`](/advanced_excel_functions/advanced_excel_engineering_hex2oct_function.htm)将十六进制数转换为八进制数 |
| 27 | [`IMABS`](/advanced_excel_functions/advanced_excel_engineering_imabs_function.htm)返回复数的绝对值（模） |
| 28 | [`IMAGINARY`](/advanced_excel_functions/advanced_excel_engineering_imaginary_function.htm)返回复数的虚部系数 |
| 29 | [`IMARGUMENT`](/advanced_excel_functions/advanced_excel_engineering_imargument_function.htm)返回参数 theta，以弧度表示的角度 |
| 30 | [`IMCONJUGATE`](/advanced_excel_functions/advanced_excel_engineering_imconjugate_function.htm)返回复数的复共轭 |
| 31 | [`IMCOS`](/advanced_excel_functions/advanced_excel_engineering_imcos_function.htm)返回复数的余弦 |
| 32 | [`IMCOSH`](/advanced_excel_functions/advanced_excel_engineering_imcosh_function.htm)返回复数的双曲余弦 |
| 33 | [`IMCOT`](/advanced_excel_functions/advanced_excel_engineering_imcot_function.htm)返回复数的余切 |
| 34 | [`IMCSC`](/advanced_excel_functions/advanced_excel_engineering_imcsc_function.htm)返回复数的余割 |
| 35 | [`IMCSCH`](/advanced_excel_functions/advanced_excel_engineering_imcsch_function.htm)返回复数的双曲余割 |
| 36 | [`IMDIV`](/advanced_excel_functions/advanced_excel_engineering_imdiv_function.htm)返回两个复数的商 |
| 37 | [`IMEXP`](/advanced_excel_functions/advanced_excel_engineering_imexp_function.htm)返回复数的指数 |
| 38 | [`IMLN`](/advanced_excel_functions/advanced_excel_engineering_imln_function.htm)返回复数的自然对数 |
| 39 | [`IMLOG2`](/advanced_excel_functions/advanced_excel_engineering_imlog2_function.htm)返回复数以 2 为底的对数 |
| 40 | [`IMLOG10`](/advanced_excel_functions/advanced_excel_engineering_imlog10_function.htm)返回复数以 10 为底的对数 |
| 41 | [`IMPOWER`](/advanced_excel_functions/advanced_excel_engineering_impower_function.htm)返回一个复数的整数次方 |
| 42 | [`IMPRODUCT`](/advanced_excel_functions/advanced_excel_engineering_improduct_function.htm)返回复数的乘积 |
| 43 | [`IMREAL`](/advanced_excel_functions/advanced_excel_engineering_imreal_function.htm)返回复数的实数系数 |
| 44 | [`IMSEC`](/advanced_excel_functions/advanced_excel_engineering_imsec_function.htm)返回复数的正割 |
| 45 | [`IMSECH`](/advanced_excel_functions/advanced_excel_engineering_imsech_function.htm)返回复数的双曲正割 |
| 46 | [`IMSIN`](/advanced_excel_functions/advanced_excel_engineering_imsin_function.htm)返回复数的正弦值 |
| 47 | [`IMSINH`](/advanced_excel_functions/advanced_excel_engineering_msinh_function.htm)返回复数的双曲正弦值 |
| 48 | [`IMSQRT`](/advanced_excel_functions/advanced_excel_engineering_imsqrt_function.htm)返回复数的平方根 |
| 49 | [`IMSUB`](/advanced_excel_functions/advanced_excel_engineering_imsub_function.htm)返回两个复数的差 |
| 50 | [`IMSUM`](/advanced_excel_functions/advanced_excel_engineering_imsum_function.htm)返回复数之和 |
| 51 | [`IMTAN`](/advanced_excel_functions/advanced_excel_engineering_imtan_function.htm)返回复数的正切值 |
| 52 | [`OCT2BIN`](/advanced_excel_functions/advanced_excel_engineering_oct2bin_function.htm)将八进制数转换为二进制数 |
| 53 | [`OCT2DEC`](/advanced_excel_functions/advanced_excel_engineering_oct2dec_function.htm)将八进制数转换为十进制数 |
| 54 | [`OCT2HEX`](/advanced_excel_functions/advanced_excel_engineering_oct2hex_function.htm)将八进制数转换为十六进制数 |