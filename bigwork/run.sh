#!/bin/bash

# GitHub User Data Crawler Script
echo "GitHub User Data Crawler"
echo "========================"
echo "1. Crawl data only"
echo "2. Crawl and store data"
echo "3. Crawl, store and visualize"
echo "4. Crawl, store, visualize and analyze"
echo "5. Run with custom parameters"
echo "0. Exit"

echo -n "Enter your choice: "
read choice

case $choice in
    1)
        python main.py --crawl
        ;;
    2)
        echo -n "Enter storage format (txt/csv/excel/mdb): "
        read format
        python main.py --crawl --store --format $format
        ;;
    3)
        echo -n "Enter storage format (txt/csv/excel/mdb): "
        read format
        python main.py --crawl --store --visualize --format $format
        ;;
    4)
        echo -n "Enter storage format (txt/csv/excel/mdb): "
        read format
        python main.py --all --format $format
        ;;
    5)
        echo "Running with custom parameters..."
        echo "Use --help for more information"
        echo -n "Enter your command: "
        read command
        python main.py $command
        ;;
    0)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo "Invalid choice"
        ;;
esac
