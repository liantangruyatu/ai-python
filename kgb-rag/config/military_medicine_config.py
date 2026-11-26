# 军事医学领域配置

# 知识图谱构建配置
MILITARY_MEDICINE_CONFIG = {
    # 领域本体配置
    'ontology': {
        'entity_types': [
            'Soldier',  # 伤员
            'Wound',    # 伤情
            'FirstAid', # 急救方法
            'Medication', # 药物
            'MedicalEquipment', # 医疗装备
            'Environment', # 环境
            'Disease', # 疾病
            'TacticalAction' # 战术行动
        ],
        'relationship_types': [
            'TREAT',        # 治疗
            'USE',          # 使用
            'OCCUR',        # 发生
            'AFFECT',       # 影响
            'CONTAIN',      # 包含
            'BELONG_TO',    # 属于
            'COMPLICATE_WITH' # 并发
        ]
    },
    
    # 数据导入配置
    'data_import': {
        'source_directories': ['data/military_medicine/excel', 'data/military_medicine/csv'],
        'supported_formats': ['xlsx', 'csv'],
        'encoding': 'utf-8',
        'batch_size': 1000
    },
    
    # 数据验证配置
    'data_validation': {
        'required_fields': {
            'Soldier': ['id', 'name', 'unit'],
            'Wound': ['id', 'type', 'severity'],
            'FirstAid': ['id', 'name', 'steps'],
            'Medication': ['id', 'name', 'indications', 'dosage'],
            'MedicalEquipment': ['id', 'name', 'type', 'usage'],
            'Environment': ['id', 'type', 'conditions'],
            'Disease': ['id', 'name', 'symptoms', 'treatment'],
            'TacticalAction': ['id', 'type', 'location']
        },
        'validation_rules': {
            'severity': ['轻伤', '中度伤', '重伤', '死亡'],
            'environment_type': ['高原', '高温', '低温', '辐射', '化学污染', '生物污染']
        }
    },
    
    # 知识更新配置
    'knowledge_update': {
        'update_interval_days': 30,  # 定期更新间隔（天）
        'update_sources': [
            'military_medical_journals',
            'army_health_guidelines',
            'combat_exercise_reports'
        ]
    },
    
    # 领域特定参数
    'domain_specific': {
        'wound_classification': {
            'categories': ['火器伤', '爆炸伤', '冷兵器伤', '烧伤', '冻伤', '化学伤', '生物伤'],
            'severity_levels': ['轻伤', '中度伤', '重伤', '死亡']
        },
        'first_aid_priorities': ['止血', '包扎', '固定', '搬运', '心肺复苏'],
        'military_operations': ['进攻', '防御', '撤离', '维和', '人道主义救援']
    }
}

# 军事医学领域提示词模板配置
MILITARY_MEDICINE_PROMPTS = {
    # Cypher生成提示词
    'cypher_generation': {
        'pre_msg': '''
        System:Your task is to convert questions about military medicine to Cypher queries to query the Neo4j database.
        Use only the provided relationship types and properties.
        Do not use any other relationship types or properties that are not provided.
        If you cannot generate a Cypher statement based on the provided schema, explain the reason to the user.
        You must return something in your every Cypher statement.
        Pay attention to the direction of the arrow in the relationship and don't have an arrow direction that violates the rules.
        Here is the schema:{{schema}}
        ''',
        'prompt_template': '''
        {{pre_msg}}
        我的问题: