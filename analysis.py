import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    # Author: 24f1002416@ds.study.iitm.ac.in
    # Interactive Data Analysis Notebook
    # This notebook demonstrates reactive programming with Marimo
    # to analyze relationships between variables in a dataset

    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    mo.md(
        """
        # Interactive Data Analysis Notebook

        **Author:** 24f1002416@ds.study.iitm.ac.in

        This notebook demonstrates the relationship between sample size and
        statistical properties of randomly generated data.

        ## Overview

        We'll explore how changing the sample size affects:
        - Mean and standard deviation
        - Distribution shape
        - Statistical confidence
        """
    )
    return mo, np, pd, plt


@app.cell
def __(mo):
    # CELL 1: Interactive Controls
    # This cell defines the interactive slider widget
    # The slider controls the sample size for our data analysis
    # All dependent cells will automatically update when this changes

    sample_size_slider = mo.ui.slider(
        start=10,
        stop=1000,
        step=10,
        value=100,
        label="Sample Size",
        show_value=True
    )

    # Display the slider with instructions
    mo.md(
        f"""
        ## 🎛️ Interactive Controls

        Adjust the sample size to see how it affects the analysis:

        {sample_size_slider}

        **Current sample size:** {sample_size_slider.value}
        """
    )
    return sample_size_slider,


@app.cell
def __(np, sample_size_slider):
    # CELL 2: Data Generation (depends on sample_size_slider)
    # This cell generates random data based on the slider value
    # When the slider changes, this cell automatically re-executes
    # The data follows a normal distribution with mean=50, std=15

    # Extract the current sample size from the slider
    n_samples = sample_size_slider.value

    # Generate random data with normal distribution
    np.random.seed(42)  # For reproducibility
    data = np.random.normal(loc=50, scale=15, size=n_samples)

    # Calculate statistical properties
    data_mean = np.mean(data)
    data_std = np.std(data)
    data_min = np.min(data)
    data_max = np.max(data)

    # Store in a dictionary for easy access
    stats = {
        'mean': data_mean,
        'std': data_std,
        'min': data_min,
        'max': data_max,
        'count': n_samples
    }

    return data, data_max, data_mean, data_min, data_std, n_samples, stats


@app.cell
def __(mo, stats, sample_size_slider):
    # CELL 3: Dynamic Statistics Display (depends on data from CELL 2)
    # This cell creates dynamic markdown output showing statistics
    # The content changes reactively based on the slider value
    # Demonstrates how Marimo automatically tracks dependencies

    # Create visual indicators based on sample size
    confidence_level = "High 🟢" if sample_size_slider.value >= 300 else \
                      "Medium 🟡" if sample_size_slider.value >= 100 else \
                      "Low 🔴"

    # Generate progress bar for sample size
    progress_bars = "█" * (sample_size_slider.value // 50)

    mo.md(
        f"""
        ## 📊 Statistical Summary

        **Sample Size:** {stats['count']} {progress_bars}

        | Metric | Value |
        |--------|-------|
        | Mean | {stats['mean']:.2f} |
        | Std Dev | {stats['std']:.2f} |
        | Min | {stats['min']:.2f} |
        | Max | {stats['max']:.2f} |

        **Statistical Confidence:** {confidence_level}

        ---

        ### 💡 Interpretation

        - With **{stats['count']} samples**, the mean is approximately **{stats['mean']:.1f}**
        - The standard deviation of **{stats['std']:.2f}** indicates {'low' if stats['std'] < 10 else 'moderate' if stats['std'] < 20 else 'high'} variability
        - Standard error: **{stats['std'] / (stats['count'] ** 0.5):.3f}**
        """
    )
    return confidence_level, progress_bars


@app.cell
def __(data, mo, plt, stats):
    # CELL 4: Visualization (depends on data from CELL 2)
    # This cell creates a histogram visualization of the data
    # Automatically updates when the slider changes
    # Shows the distribution shape and overlays the mean

    # Create the plot
    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot histogram
    ax.hist(data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')

    # Add vertical line for mean
    ax.axvline(stats['mean'], color='red', linestyle='--', linewidth=2,
               label=f'Mean: {stats["mean"]:.2f}')

    # Add labels and title
    ax.set_xlabel('Value', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title(f'Distribution of {stats["count"]} Random Samples', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()

    # Display the plot in Marimo
    visualization = mo.md(
        f"""
        ## 📈 Data Visualization

        The histogram below shows the distribution of **{stats['count']} samples**:
        """
    )

    (visualization, plt.gca())
    return ax, fig, visualization


@app.cell
def __(mo, n_samples, pd, stats):
    # CELL 5: Data Table Display (depends on data from CELL 2)
    # Creates a summary table showing how sample size affects precision
    # Demonstrates the Central Limit Theorem effect

    # Create a comparison table for different sample sizes
    sample_sizes = [10, 50, 100, 500, 1000]
    standard_errors = [15 / (n ** 0.5) for n in sample_sizes]

    comparison_df = pd.DataFrame({
        'Sample Size': sample_sizes,
        'Standard Error': [f'{se:.3f}' for se in standard_errors],
        'Confidence': ['Low' if n < 100 else 'Medium' if n < 300 else 'High' for n in sample_sizes]
    })

    current_se = stats['std'] / (n_samples ** 0.5)

    mo.md(
        f"""
        ## 📋 Sample Size Impact Analysis

        **Current Standard Error:** {current_se:.3f}

        As sample size increases, standard error decreases (Central Limit Theorem):

        {mo.ui.table(comparison_df)}

        ### Key Insights:

        - Larger samples provide more precise estimates
        - Standard error is inversely proportional to √n
        - Your current sample size of **{n_samples}** gives a standard error of **{current_se:.3f}**
        """
    )
    return comparison_df, current_se, sample_sizes, standard_errors


@app.cell
def __(mo, sample_size_slider):
    # CELL 6: Interactive Recommendations (depends on slider)
    # Provides dynamic recommendations based on the chosen sample size
    # Another example of reactive markdown content

    size = sample_size_slider.value

    if size < 30:
        recommendation = """
        ⚠️ **Warning:** Sample size is very small (< 30)
        - Results may not be reliable
        - Consider increasing to at least 100 for better estimates
        - T-distribution should be used instead of normal distribution
        """
        emoji = "🔴"
    elif size < 100:
        recommendation = """
        ⚡ **Moderate:** Sample size is acceptable but could be better
        - Results are reasonably reliable
        - Consider increasing to 300+ for high confidence
        - Normal approximation is appropriate
        """
        emoji = "🟡"
    else:
        recommendation = """
        ✅ **Excellent:** Sample size is sufficient
        - Results are statistically reliable
        - Central Limit Theorem applies strongly
        - Confidence intervals will be narrow
        """
        emoji = "🟢"

    mo.md(
        f"""
        ## 🎯 Recommendations

        {emoji} **Status for n={size}**

        {recommendation}

        ---

        ### 📚 Statistical Notes

        - **Minimum recommended sample size:** 30 (for CLT to apply)
        - **Good sample size:** 100+ (for reliable estimates)
        - **Excellent sample size:** 300+ (for high confidence)

        **Your choice:** {size} samples {'✨' * (size // 200)}
        """
    )
    return emoji, recommendation, size


@app.cell
def __(mo):
    # CELL 7: Footer and Documentation
    # Final cell with contact information and data flow documentation

    mo.md(
        """
        ---

        ## 📖 Data Flow Documentation

        This notebook demonstrates Marimo's reactive execution model:

        ```
        CELL 1: Import libraries and display title
                ↓
        CELL 2: Create interactive slider widget
                ↓
        CELL 3: Generate data based on slider value
                ↓ (depends on CELL 2)
        CELL 4: Calculate and display statistics
                ↓ (depends on CELL 3)
        CELL 5: Create visualization
                ↓ (depends on CELL 3)
        CELL 6: Display data table and comparisons
                ↓ (depends on CELL 3)
        CELL 7: Provide dynamic recommendations
                ↓ (depends on CELL 2)
        CELL 8: Footer and documentation
        ```

        ### 🔄 Reactive Updates

        When you move the slider in CELL 2:
        1. CELL 3 automatically regenerates the data
        2. CELL 4 recalculates statistics
        3. CELL 5 updates the visualization
        4. CELL 6 refreshes the comparison table
        5. CELL 7 updates recommendations

        This is the power of reactive programming! 🚀

        ---

        **Contact:** 24f1002416@ds.study.iitm.ac.in

        **Created with:** Marimo - Reactive Python Notebooks
        """
    )
    return


if __name__ == "__main__":
    app.run()
