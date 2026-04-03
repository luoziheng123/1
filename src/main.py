import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor

# ✅ 改成当前目录导入（关键）
from config import *
from logger import logger
from preprocess import load_and_clean_data
from utils import evaluate_model

# ❌ 先不要用不存在的函数
# from visualize import plot_feature_importance, plot_metrics


def main():
    logger.info("=== 流程启动 ===")

    np.random.seed(RANDOM_STATE)
    logger.info(f"系统种子已设为: {RANDOM_STATE}")

    # =========================
    # 数据加载
    # =========================
    df = load_and_clean_data()

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # =========================
    # 划分数据
    # =========================
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE
    )

    # =========================
    # 模型
    # =========================
    model = RandomForestRegressor(random_state=RANDOM_STATE)

    logger.info("执行 GridSearchCV 自动调优...")

    grid_search = GridSearchCV(
        model,
        PARAM_GRID,
        cv=5,
        scoring='r2',
        n_jobs=-1
    )

    grid_search.fit(X_train, y_train)

    best_model = grid_search.best_estimator_

    logger.info(f"最佳参数选择: {grid_search.best_params_}")

    # =========================
    # 预测
    # =========================
    y_pred = best_model.predict(X_test)

    r2, mae, rmse = evaluate_model(y_test, y_pred)

    logger.info(f"R2: {r2:.4f}")
    logger.info(f"MAE: {mae:.4f}")
    logger.info(f"RMSE: {rmse:.4f}")

    # =========================
    # 新材料预测
    # =========================
    new_data = np.array(NEW_MATERIAL_INPUT).reshape(1, -1)
    pred = best_model.predict(new_data)

    logger.info(f"新材料预测 YS 结果: {pred[0]:.2f} MPa")

    logger.info("=== 任务已完成 ===")


if __name__ == "__main__":
    main()