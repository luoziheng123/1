import pandas as pd
import os
from src.config import DATA_PATH, CLEAN_DATA_PATH
from src.logger import logger

def load_and_clean_data():
    if os.path.exists(CLEAN_DATA_PATH):
        logger.info("检测到已清洗数据，直接加载...")
        return pd.read_csv(CLEAN_DATA_PATH)

    logger.info("执行数据清洗...")

    df = pd.read_csv(DATA_PATH)

    # 删除空值
    df = df.dropna()

    # 转换数值类型
    df = df.apply(pd.to_numeric, errors='coerce')
    df = df.dropna()

    # 保存
    os.makedirs(os.path.dirname(CLEAN_DATA_PATH), exist_ok=True)
    df.to_csv(CLEAN_DATA_PATH, index=False)

    logger.info(f"清洗完成，数据已保存: {CLEAN_DATA_PATH}")

    return df