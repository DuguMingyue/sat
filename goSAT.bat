@echo off
setlocal enabledelayedexpansion

REM 设置 scale 参数
set "scale=1.0"

REM 创建输出目录
if not exist "output" (
    mkdir "output"
)

REM 遍历所有 .off 文件
for %%f in (*.off) do (
    set "filename=%%~nf"
    echo Processing !filename!.off

    if not exist "output\!filename!" (
        mkdir "output\!filename!"
    )

    for %%d in (0.02 0.03 0.04 0.05) do (
        echo Running scale-axis.bat !filename! %%d !scale!
        powershell -ExecutionPolicy Bypass -File "gosat.ps1" "!filename!" "%%d" "!scale!"
    )
)

echo All processing done.
pause
