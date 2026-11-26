@echo off

:: GitHub User Data Crawler Script
echo GitHub User Data Crawler
echo ========================
echo 1. Crawl data only
echo 2. Crawl and store data
echo 3. Crawl, store and visualize
echo 4. Crawl, store, visualize and analyze
echo 5. Run with custom parameters
echo 0. Exit

echo Enter your choice:
set /p choice=

if %choice%==1 goto crawl_only
if %choice%==2 goto crawl_store
if %choice%==3 goto crawl_store_visualize
if %choice%==4 goto all
if %choice%==5 goto custom
if %choice%==0 goto exit

:crawl_only
python main.py --crawl
goto end

:crawl_store
echo Enter storage format (txt/csv/excel/mdb):
set /p format=
python main.py --crawl --store --format %format%
goto end

:crawl_store_visualize
echo Enter storage format (txt/csv/excel/mdb):
set /p format=
python main.py --crawl --store --visualize --format %format%
goto end

:all
echo Enter storage format (txt/csv/excel/mdb):
set /p format=
python main.py --all --format %format%
goto end

:custom
echo Running with custom parameters...
echo Use --help for more information
echo Enter your command:
set /p command=
python main.py %command%
goto end

:exit
echo Exiting...
goto end

:end
echo Task completed!
pause
