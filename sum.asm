LOAD    R1, #1      ; R1 = 1（从 1 开始）
LOAD    R2, #5      ; R2 = N（测试用 N=5）
LOAD    R0, #0      ; R0 = 0（和初始化为 0）
ADDR    R0, R1      ; R0 = R0 + R1  累加
ADDi    R1, #1      ; R1 = R1 + 1
SUBi    R2, #1      ; R2 = R2 - 1
JNZ     03          ; 非零则跳回地址 3 继续循环
HALT                ; 结束