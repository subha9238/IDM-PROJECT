import os
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Create Output Folder
output_folder = "Output"
os.makedirs(output_folder, exist_ok=True)

# Read India GeoJSON
india = gpd.read_file("india_state.geojson")

# Disaster Data
data = {
    "State": [
        "Jammu and Kashmir",
        "Himachal Pradesh",
        "Punjab",
        "Haryana",
        "Delhi",
        "Rajasthan",
        "Gujarat",
        "Maharashtra",
        "Goa",
        "Karnataka",
        "Kerala",
        "Tamil Nadu",
        "Andhra Pradesh",
        "Telangana",
        "Orissa",
        "West Bengal",
        "Bihar",
        "Jharkhand",
        "Chhattisgarh",
        "Madhya Pradesh",
        "Uttar Pradesh",
        "Assam",
        "Arunachal Pradesh",
        "Meghalaya",
        "Nagaland",
        "Manipur",
        "Mizoram",
        "Tripura",
        "Sikkim"
    ],

    "Earthquake": [
        "V","IV","III","III","IV",
        "II","III","III","III",
        "II","III","II","II",
        "II","III","III","IV",
        "II","II","II","III",
        "V","V","V","V","V",
        "V","V","IV"
    ],

    "Flood": [
        "Medium","Medium","Low","Low","Medium",
        "Low","Medium","Medium","Low",
        "Low","High","Medium","High",
        "Medium","Very High","High",
        "Very High","Medium","Medium",
        "Low","High","Very High",
        "High","High","High","High",
        "High","High","Medium"
    ],

    "Cyclone": [
        "Low","Low","Low","Low","Low",
        "Low","Medium","Medium","Low",
        "Low","Medium","High","Very High",
        "Medium","Very High","High",
        "Low","Low","Low","Low",
        "Low","Medium","Medium",
        "Medium","Medium","Medium",
        "Medium","Medium","Low"
    ],

    "Drought": [
        "Low","Low","Low","Low","Low",
        "Very High","High","High","Medium",
        "Medium","Low","Low","Medium",
        "Medium","Low","Low",
        "Low","Low","Medium","Medium",
        "Low","Low","Low","Low",
        "Low","Low","Low","Low","Low"
    ]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Merge GeoJSON with disaster data
merged = india.merge(
    df,
    left_on="NAME_1",
    right_on="State"
)

# Disaster Styles
disasters = {

    "Earthquake": {
        "colors": {
            "II": "#d4f0ff",
            "III": "#74c0fc",
            "IV": "#1c7ed6",
            "V": "#0b3d91"
        },
        "title": "EARTHQUAKE MAP",
        "file": "earthquake_map.png"
    },

    "Flood": {
        "colors": {
            "Low": "#d0f4de",
            "Medium": "#95d5b2",
            "High": "#40916c",
            "Very High": "#1b4332"
        },
        "title": "FLOOD MAP",
        "file": "flood_map.png"
    },

    "Cyclone": {
        "colors": {
            "Low": "#ffe5ec",
            "Medium": "#ffb3c6",
            "High": "#ff4d6d",
            "Very High": "#c9184a"
        },
        "title": "CYCLONE MAP",
        "file": "cyclone_map.png"
    },

    "Drought": {
        "colors": {
            "Low": "#fff3bf",
            "Medium": "#ffd43b",
            "High": "#fab005",
            "Very High": "#e67700"
        },
        "title": "DROUGHT MAP",
        "file": "drought_map.png"
    }
}

# Generate Maps
for disaster, info in disasters.items():

    fig, ax = plt.subplots(figsize=(14, 16))

    # Assign colors
    merged["plot_color"] = merged[disaster].map(
        info["colors"]
    )

    # Plot map
    merged.plot(
        color=merged["plot_color"],
        edgecolor="black",
        linewidth=0.7,
        ax=ax
    )

    # Add state labels
    for idx, row in merged.iterrows():

        point = row.geometry.representative_point()

        ax.annotate(
            text=row["NAME_1"],
            xy=(point.x, point.y),
            fontsize=5,
            ha='center',
            color='black'
        )

    # Title
    ax.set_title(
        info["title"],
        fontsize=22,
        fontweight='bold',
        color='#222222',
        pad=20
    )

    # Axis labels
    ax.set_xlabel(
        "Longitude",
        fontsize=12,
        fontweight='bold'
    )

    ax.set_ylabel(
        "Latitude",
        fontsize=12,
        fontweight='bold'
    )

    # Grid
    ax.grid(
        True,
        linestyle='--',
        linewidth=0.4,
        alpha=0.4
    )

    # Legend
    patches = []

    for level, color in info["colors"].items():

        patches.append(
            mpatches.Patch(
                color=color,
                label=level
            )
        )

    ax.legend(
        handles=patches,
        title="Risk Level",
        loc='lower left',
        fontsize=10,
        title_fontsize=12
    )

    # Footer
    plt.figtext(
        0.5,
        0.02,
        "Disaster Risk Visualization Map",
        ha='center',
        fontsize=10,
        color='gray'
    )

    # Background color
    fig.patch.set_facecolor('#f8f9fa')

    # Save Image
    output_path = os.path.join(
        output_folder,
        info["file"]
    )

    plt.savefig(
        output_path,
        dpi=500,
        bbox_inches='tight'
    )

    plt.show()

print("\nAll disaster maps generated successfully!")
