@echo off
chcp 65001 > nul
echo ====================================
echo B站视频数据 - MySQL快速存储工具
echo ====================================
echo.
echo 请确保已安装 mysql-connector-python
echo 如果未安装，请先运行: pip install mysql-connector-python
echo.
set /p password="请输入MySQL密码: "
echo.
echo 正在保存数据到MySQL...
python save_to_mysql_cmd.py --password %password%
echo.
pause