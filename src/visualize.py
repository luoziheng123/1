import matplotlib.pyplot as plt
import os

VISUAL_DIR = "visualize"
os.makedirs(VISUAL_DIR, exist_ok=True)


def plot_learning_curve(epoch, train, val, title, filename):
    plt.figure()
    plt.plot(epoch, train, label="Train")
    plt.plot(epoch, val, label="Validation")
    plt.xlabel("Epoch")
    plt.ylabel("Score")
    plt.title(title)
    plt.legend()
    plt.savefig(os.path.join(VISUAL_DIR, filename))
    plt.close()


def plot_mse_curve(epoch, train, val, title, filename):
    plt.figure()
    plt.plot(epoch, train, label="Train MSE")
    plt.plot(epoch, val, label="Val MSE")
    plt.xlabel("Epoch")
    plt.ylabel("MSE")
    plt.title(title)
    plt.legend()
    plt.savefig(os.path.join(VISUAL_DIR, filename))
    plt.close()


def plot_scatter(y_true, y_pred, title, filename):
    plt.figure()
    plt.scatter(y_true, y_pred)

    min_val = min(min(y_true), min(y_pred))
    max_val = max(max(y_true), max(y_pred))

    plt.plot([min_val, max_val], [min_val, max_val])  # y=x

    plt.xlabel("True")
    plt.ylabel("Predicted")
    plt.title(title)

    plt.savefig(os.path.join(VISUAL_DIR, filename))
    plt.close()