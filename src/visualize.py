import matplotlib.pyplot as plt

def visualize(clean_df):
    plt.figure(figsize=(10,6))

    # Plot monthly Florida medium listing prices
    plt.plot(
        clean_df["date"],
        clean_df["median_listing_price"]
    )

    plt.title("Florida Median Listing Price Over Time")
    plt.xlabel("Date")
    plt.ylabel("Median Listing Price (USD)")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "img/florida_median_listing_price.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()