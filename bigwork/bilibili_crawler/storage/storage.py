import json
import csv
import os
from typing import List, Dict, Any
import pandas as pd

class DataStorage:
    def __init__(self, output_dir: str = "./output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
    
    def save_to_txt(self, data: List[Dict[str, Any]], filename: str = "bilibili_videos.txt") -> str:
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            for item in data:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        
        return filepath
    
    def save_to_csv(self, data: List[Dict[str, Any]], filename: str = "bilibili_videos.csv") -> str:
        filepath = os.path.join(self.output_dir, filename)
        
        if not data:
            return filepath
        
        # 提取所有可能的字段
        fields = set()
        for item in data:
            fields.update(item.keys())
        fields = list(fields)
        
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            for item in data:
                writer.writerow(item)
        
        return filepath
    
    def save_to_excel(self, data: List[Dict[str, Any]], filename: str = "bilibili_videos.xlsx") -> str:
        filepath = os.path.join(self.output_dir, filename)
        
        if not data:
            return filepath
        
        df = pd.DataFrame(data)
        df.to_excel(filepath, index=False)
        
        return filepath
    
    def save_to_mdb(self, data: List[Dict[str, Any]], filename: str = "bilibili_videos.mdb") -> str:
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            import pyodbc
            import sqlite3
            
            # 使用SQLite作为替代，因为Access MDB需要特定的驱动
            # 实际项目中，如果需要真正的MDB文件，需要安装适当的驱动
            db_path = filepath.replace(".mdb", ".db")
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            if not data:
                conn.close()
                return db_path
            
            # 创建表
            fields = list(data[0].keys())
            create_table_sql = f"CREATE TABLE IF NOT EXISTS videos ({', '.join([f'{field} TEXT' for field in fields])})"
            cursor.execute(create_table_sql)
            
            # 插入数据
            insert_sql = f"INSERT INTO videos ({', '.join(fields)}) VALUES ({', '.join(['?' for _ in fields])})"
            for item in data:
                values = [str(item.get(field, "")) for field in fields]
                cursor.execute(insert_sql, values)
            
            conn.commit()
            conn.close()
            
            return db_path
            
        except ImportError:
            print("pyodbc not installed, saving to SQLite instead")
            db_path = filepath.replace(".mdb", ".db")
            return self._save_to_sqlite(data, db_path)
    
    def _save_to_sqlite(self, data: List[Dict[str, Any]], db_path: str) -> str:
        import sqlite3
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        if not data:
            conn.close()
            return db_path
        
        fields = list(data[0].keys())
        create_table_sql = f"CREATE TABLE IF NOT EXISTS videos ({', '.join([f'{field} TEXT' for field in fields])})"
        cursor.execute(create_table_sql)
        
        insert_sql = f"INSERT INTO videos ({', '.join(fields)}) VALUES ({', '.join(['?' for _ in fields])})"
        for item in data:
            values = [str(item.get(field, "")) for field in fields]
            cursor.execute(insert_sql, values)
        
        conn.commit()
        conn.close()
        
        return db_path
    
    def save_to_mysql(self, data: List[Dict[str, Any]], host: str = "localhost", port: int = 3306, 
                      user: str = "root", password: str = "", database: str = "bilibili", 
                      table: str = "videos") -> bool:
        try:
            import mysql.connector
            from mysql.connector import Error
            
            connection = mysql.connector.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database=database
            )
            
            if connection.is_connected():
                cursor = connection.cursor()
                
                if not data:
                    cursor.close()
                    connection.close()
                    return True
                
                fields = list(data[0].keys())
                field_types = {}
                for field in fields:
                    field_types[field] = "LONGTEXT"
                
                drop_table_sql = f"DROP TABLE IF EXISTS {table}"
                cursor.execute(drop_table_sql)
                
                create_table_sql = f"CREATE TABLE {table} (id INT AUTO_INCREMENT PRIMARY KEY, "
                create_table_sql += ", ".join([f"`{field}` {field_types.get(field, 'LONGTEXT')}" for field in fields])
                create_table_sql += ")"
                cursor.execute(create_table_sql)
                
                insert_sql = f"INSERT INTO {table} ({', '.join(['`' + f + '`' for f in fields])}) VALUES ({', '.join(['%s' for _ in fields])})"
                
                for item in data:
                    values = []
                    for field in fields:
                        value = item.get(field, "")
                        if value is None or (isinstance(value, float) and str(value) == 'nan'):
                            value = ""
                        values.append(str(value))
                    cursor.execute(insert_sql, values)
                
                connection.commit()
                cursor.close()
                connection.close()
                print(f"Successfully saved {len(data)} records to MySQL database '{database}', table '{table}'")
                return True
                
        except ImportError:
            print("mysql-connector-python not installed. Please install it with: pip install mysql-connector-python")
            return False
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return False
        except Exception as e:
            print(f"Error saving to MySQL: {e}")
            return False
    
    def save(self, data: List[Dict[str, Any]], format: str = "csv", filename: str = None) -> str:
        format = format.lower()
        
        if filename is None:
            filename = f"bilibili_videos.{format}"
        
        if format == "txt":
            return self.save_to_txt(data, filename)
        elif format == "csv":
            return self.save_to_csv(data, filename)
        elif format == "excel" or format == "xlsx":
            if not filename.endswith(".xlsx"):
                filename = filename.rsplit(".", 1)[0] + ".xlsx"
            return self.save_to_excel(data, filename)
        elif format == "mdb":
            if not filename.endswith(".mdb"):
                filename = filename.rsplit(".", 1)[0] + ".mdb"
            return self.save_to_mdb(data, filename)
        else:
            raise ValueError(f"Unsupported format: {format}")
