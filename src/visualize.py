import matplotlib.pyplot as plt


def visualize(image, title="Input", cmap="gray"):
    plt.figure(figsize=(5, 5))
    plt.imshow(image, cmap=cmap)
    plt.title(title)
    plt.show()


def compare_images(original, feature_map, title="Feature Map"):
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    axes[0].imshow(original, cmap="gray")
    axes[0].set_title("Original Image")
    axes[0].axis("off")

    axes[1].imshow(feature_map, cmap="gray")
    axes[1].set_title(title)
    axes[1].axis("off")

    plt.tight_layout()
    plt.show()
