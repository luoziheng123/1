import os

# 项目路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "materials.csv")
CLEAN_DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "cleaned_materials.csv")

LOG_DIR = os.path.join(BASE_DIR, "logs")
VISUAL_DIR = os.path.join(BASE_DIR, "visualize")

# 随机种子
RANDOM_STATE = 42

# 训练参数
TEST_SIZE = 0.2

# 特征列（根据你的数据自行修改）
FEATURE_COLUMNS = [
    "T1", "T2", "T3", "T4", "T5",
    "T6", "T7", "T8", "T9"
]

TARGET_COLUMN = "YS"

# 新材料输入
NEW_MATERIAL_INPUT = [160, 600, 100, 30, 97, 56, 16377, 565, 30]

# GridSearch参数
PARAM_GRID = {
    "n_estimators": [100, 200],
    "max_depth": [5, 10, None],
    "min_samples_split": [2, 5],
    "min_samples_leaf": [1, 2]
}