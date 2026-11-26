import os
import pandas as pd
import json
from config import military_medicine_config
from graph_database import GraphData
from config import neo4j_config

class MilitaryMedicineKnowledgeBuilder:
    """
    军事医学领域知识图谱构建器
    用于导入、验证和构建军事医学领域的知识图谱
    """
    
    def __init__(self):
        # 加载配置
        self.config = military_medicine_config.MILITARY_MEDICINE_CONFIG
        
        # 初始化图数据库连接
        self.graph = GraphData(uri=neo4j_config.url,
                               user=neo4j_config.username,
                               password=neo4j_config.password)
        
        # 创建数据目录（如果不存在）
        self._create_data_directories()
    
    def _create_data_directories(self):
        """创建数据目录"""
        for dir_path in self.config['data_import']['source_directories']:
            if not os.path.exists(dir_path):
                os.makedirs(dir_path)
    
    def import_data(self):
        """导入军事医学数据"""
        print("开始导入军事医学数据...")
        
        # 获取所有支持的文件
        files = []
        for directory in self.config['data_import']['source_directories']:
            if os.path.exists(directory):
                for filename in os.listdir(directory):
                    file_ext = filename.split('.')[-1].lower()
                    if file_ext in self.config['data_import']['supported_formats']:
                        files.append(os.path.join(directory, filename))
        
        # 导入每个文件
        for file_path in files:
            print(f"导入文件: {file_path}")
            try:
                # 根据文件类型读取数据
                if file_path.endswith('.xlsx'):
                    df = pd.read_excel(file_path)
                elif file_path.endswith('.csv'):
                    df = pd.read_csv(file_path, encoding=self.config['data_import']['encoding'])
                
                # 获取实体类型（从文件名或Sheet名推断）
                entity_type = self._infer_entity_type(file_path)
                
                if entity_type:
                    # 验证数据
                    if self._validate_data(df, entity_type):
                        # 导入到知识图谱
                        self._import_to_graph(df, entity_type)
                        print(f"文件 {file_path} 导入成功！")
                    else:
                        print(f"文件 {file_path} 数据验证失败，跳过导入！")
                else:
                    print(f"无法推断文件 {file_path} 的实体类型，跳过导入！")
            
            except Exception as e:
                print(f"导入文件 {file_path} 时出错: {str(e)}")
        
        print("军事医学数据导入完成！")
    
    def _infer_entity_type(self, file_path):
        """根据文件路径或内容推断实体类型"""
        # 从文件名推断
        filename = os.path.basename(file_path)
        for entity_type in self.config['ontology']['entity_types']:
            if entity_type.lower() in filename.lower():
                return entity_type
        
        # 从文件内容推断（读取前几行）
        try:
            if file_path.endswith('.xlsx'):
                df = pd.read_excel(file_path, nrows=5)
            elif file_path.endswith('.csv'):
                df = pd.read_csv(file_path, nrows=5, encoding=self.config['data_import']['encoding'])
            
            for entity_type in self.config['ontology']['entity_types']:
                required_fields = self.config['data_validation']['required_fields'].get(entity_type, [])
                if all(field in df.columns for field in required_fields):
                    return entity_type
        except:
            pass
        
        return None
    
    def _validate_data(self, df, entity_type):
        """验证数据的完整性和正确性"""
        print(f"验证 {entity_type} 类型数据...")
        
        # 检查必填字段
        required_fields = self.config['data_validation']['required_fields'].get(entity_type, [])
        for field in required_fields:
            if field not in df.columns:
                print(f"缺少必填字段: {field}")
                return False
            
            # 检查空值
            if df[field].isnull().any():
                print(f"字段 {field} 包含空值")
                return False
        
        # 检查字段值的有效性
        validation_rules = self.config['data_validation']['validation_rules']
        for column in df.columns:
            if column in validation_rules:
                valid_values = validation_rules[column]
                if not df[column].isin(valid_values).all():
                    invalid_values = df[column][~df[column].isin(valid_values)].unique()
                    print(f"字段 {column} 包含无效值: {invalid_values}")
                    return False
        
        return True
    
    def _import_to_graph(self, df, entity_type):
        """将数据导入到知识图谱"""
        print(f"将 {entity_type} 数据导入到知识图谱...")
        
        # 批量处理数据
        batch_size = self.config['data_import']['batch_size']
        for i in range(0, len(df), batch_size):
            batch_df = df.iloc[i:i+batch_size]
            
            # 构建Cypher语句
            cypher_statements = []
            for _, row in batch_df.iterrows():
                # 创建节点
                node_props = {}
                for column in row.index:
                    # 跳过关系列（以_开头的列）
                    if not column.startswith('_'):
                        value = row[column]
                        if pd.notnull(value):
                            node_props[column] = value
                
                # 生成CREATE语句
                props_str = ', '.join([f'{k}: ${k}' for k in node_props.keys()])
                create_cypher = f"CREATE (n:{entity_type} {{ {props_str} }})"
                cypher_statements.append((create_cypher, node_props))
                
                # 处理关系（以_开头的列）
                for column in row.index:
                    if column.startswith('_') and pd.notnull(row[column]):
                        # 解析关系信息：_关系类型_目标实体类型_目标属性
                        parts = column.split('_')[1:]
                        if len(parts) >= 3:
                            rel_type = parts[0]
                            target_entity_type = parts[1]
                            target_property = '_'.join(parts[2:])
                            
                            # 生成MERGE和CREATE语句
                            merge_cypher = f"MATCH (n:{entity_type} {{id: ${'id'}}}) "
                            merge_cypher += f"MERGE (m:{target_entity_type} {{ {target_property}: ${column} }}) "
                            merge_cypher += f"CREATE (n)-[:{rel_type}]->(m)"
                            
                            rel_props = { 'id': row['id'], column: row[column] }
                            cypher_statements.append((merge_cypher, rel_props))
            
            # 执行批量导入
            self._execute_batch_cypher(cypher_statements)
    
    def _execute_batch_cypher(self, cypher_statements):
        """执行批量Cypher语句"""
        for cypher, params in cypher_statements:
            try:
                self.graph.execute_query(cypher, params)
            except Exception as e:
                print(f"执行Cypher语句时出错: {cypher}")
                print(f"参数: {params}")
                print(f"错误: {str(e)}")
    
    def build_domain_schema(self):
        """构建军事医学领域的Schema"""
        print("构建军事医学领域Schema...")
        
        # 定义领域Schema
        schema = {
            "nodes": [],
            "relationships": []
        }
        
        # 添加节点信息
        for entity_type in self.config['ontology']['entity_types']:
            node_info = {
                "label": entity_type,
                "properties": []
            }
            
            # 添加属性信息
            if entity_type in self.config['data_validation']['required_fields']:
                for field in self.config['data_validation']['required_fields'][entity_type]:
                    node_info["properties"].append({
                        "name": field,
                        "required": True
                    })
            
            schema["nodes"].append(node_info)
        
        # 添加关系信息
        for rel_type in self.config['ontology']['relationship_types']:
            schema["relationships"].append({
                "type": rel_type
            })
        
        # 保存Schema到文件
        with open('config/military_medicine_schema.json', 'w', encoding='utf-8') as f:
            json.dump(schema, f, ensure_ascii=False, indent=2)
        
        print("军事医学领域Schema构建完成！")
    
    def close(self):
        """关闭图数据库连接"""
        if self.graph:
            self.graph.close()


if __name__ == "__main__":
    # 创建知识图谱构建器
    builder = MilitaryMedicineKnowledgeBuilder()
    
    try:
        # 构建领域Schema
        builder.build_domain_schema()
        
        # 导入数据
        builder.import_data()
    
    finally:
        # 关闭连接
        builder.close()