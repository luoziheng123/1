import pandas as pd
from src.evaluate import evaluate
from src.visualize import plot_learning_curve, plot_mse_curve, plot_scatter

def main():
    print("=== 论文 Figure S1 复现 ===")

    # =========================
    # S1c Elastic scatter
    # =========================
    elastic = pd.read_csv("1.csv")

    r2, mae, rmse = evaluate(elastic["true"], elastic["pred"])
    print("Elastic Modulus:")
    print(f"R2={r2:.3f}, MAE={mae:.2f}, RMSE={rmse:.2f}")

    plot_scatter(
        elastic["true"],
        elastic["pred"],
        "Elastic Modulus Prediction",
        "S1c_elastic.png"
    )

    # =========================
    # S1f Strength scatter
    # =========================
    strength = pd.read_csv("2.csv")

    r2, mae, rmse = evaluate(strength["true"], strength["pred"])
    print("Compressive Strength:")
    print(f"R2={r2:.3f}, MAE={mae:.2f}, RMSE={rmse:.2f}")

    plot_scatter(
        strength["true"],
        strength["pred"],
        "Compressive Strength Prediction",
        "S1f_strength.png"
    )

    # =========================
    # Learning curves（手动数据）
    # =========================
    epoch = list(range(10, 101, 10))

    train_r2 = [0.70,0.78,0.84,0.88,0.90,0.92,0.93,0.94,0.945,0.95]
    val_r2   = [0.66,0.73,0.80,0.84,0.87,0.89,0.90,0.91,0.915,0.92]

    plot_learning_curve(epoch, train_r2, val_r2,
                        "Elastic Learning Curve", "S1a.png")

    train_r2_s = [0.68,0.76,0.82,0.86,0.89,0.91,0.92,0.93,0.935,0.94]
    val_r2_s   = [0.64,0.71,0.78,0.82,0.85,0.88,0.89,0.91,0.915,0.92]

    plot_learning_curve(epoch, train_r2_s, val_r2_s,
                        "Strength Learning Curve", "S1b.png")

    # =========================
    # MSE curves
    # =========================
    train_mse = [8e5,5.5e5,3.8e5,2.9e5,2.2e5,1.9e5,1.7e5,1.6e5,1.55e5,1.51e5]
    val_mse   = [9.5e5,6.2e5,4.5e5,3.6e5,2.8e5,2.4e5,2.1e5,1.9e5,1.8e5,1.7e5]

    plot_mse_curve(epoch, train_mse, val_mse,
                   "Elastic MSE", "S1d.png")

    train_mse_s = [30,22,16,13,11,10,9.5,9.0,8.9,8.86]
    val_mse_s   = [35,26,20,17,14,12,11,10,9.5,9.2]

    plot_mse_curve(epoch, train_mse_s, val_mse_s,
                   "Strength MSE", "S1e.png")

    print("=== 所有图已生成到 visualize/ ===")


if __name__ == "__main__":
    main()