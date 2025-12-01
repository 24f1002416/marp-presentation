# Marimo Interactive Data Analysis Notebook

An interactive, reactive notebook created with Marimo that demonstrates statistical analysis with real-time updates.

## Features Included

✅ **Email**: 24f1002416@ds.study.iitm.ac.in (appears as comment and in markdown cells)
✅ **Variable Dependencies**: Multiple cells with clear dependency chains
✅ **Interactive Slider**: Controls sample size (10-1000 samples)
✅ **Dynamic Markdown**: Content updates reactively based on slider state
✅ **Documented Data Flow**: Comments explaining cell dependencies

## What This Notebook Does

The notebook creates an interactive data analysis environment where:

1. **Slider Control** - Adjust sample size from 10 to 1000
2. **Reactive Data Generation** - Data automatically regenerates when slider changes
3. **Live Statistics** - Mean, std dev, min, max update in real-time
4. **Dynamic Visualization** - Histogram updates automatically
5. **Smart Recommendations** - AI-driven suggestions based on sample size
6. **Progress Indicators** - Visual feedback with emojis and progress bars

## Installation

Marimo requires Python 3.8+. Install using:

```bash
# Using pip
pip install marimo

# Using uv (recommended - faster)
pip install uv
uvx marimo
```

## Running the Notebook

### Option 1: Interactive Mode (Recommended)

```bash
# Run the notebook in edit mode (interactive)
marimo edit analysis.py

# Or using uvx
uvx marimo edit analysis.py
```

This will open your browser with an interactive interface where you can:
- Move the slider to change sample size
- See all cells update automatically
- View live statistics and visualizations

### Option 2: Run Mode (View Only)

```bash
# Run the notebook in view mode
marimo run analysis.py

# Or using uvx
uvx marimo run analysis.py
```

### Option 3: Export to HTML

```bash
# Export to standalone HTML file
marimo export html analysis.py -o analysis.html

# Or using uvx
uvx marimo export html analysis.py -o analysis.html
```

Then open `analysis.html` in any browser.

## Cell Structure and Dependencies

The notebook has **8 cells** with clear dependencies:

```
Cell 1: Imports & Title
   ↓
Cell 2: Interactive Slider Widget (sample_size_slider)
   ↓
Cell 3: Data Generation (depends on Cell 2)
   ↓
Cell 4: Statistics Display (depends on Cell 3)
   ↓
Cell 5: Histogram Visualization (depends on Cell 3)
   ↓
Cell 6: Comparison Table (depends on Cell 3)
   ↓
Cell 7: Dynamic Recommendations (depends on Cell 2)
   ↓
Cell 8: Footer & Documentation
```

### Key Dependencies:

- **Cell 3** depends on **Cell 2** (uses `sample_size_slider.value`)
- **Cell 4, 5, 6** depend on **Cell 3** (use `data` and `stats`)
- **Cell 7** depends on **Cell 2** (uses `sample_size_slider.value`)

## Interactive Features

### 1. Slider Widget
```python
sample_size_slider = mo.ui.slider(
    start=10, stop=1000, step=10, value=100
)
```

### 2. Dynamic Markdown
```python
mo.md(f"Current sample size: {sample_size_slider.value}")
```

### 3. Reactive Execution
When you move the slider:
- All dependent cells automatically re-execute
- No need to manually run cells
- No risk of stale outputs

## Publishing to GitHub

### Step 1: Add and Commit

```bash
# Add the notebook
git add analysis.py MARIMO_README.md

# Commit
git commit -m "Add Marimo interactive data analysis notebook"

# Push
git push
```

### Step 2: Get the Raw GitHub URL

Your raw GitHub URL will be:

```
https://raw.githubusercontent.com/24f1002416/marp-presentation/main/analysis.py
```

Or if you created a different repository:

```
https://raw.githubusercontent.com/YOUR_USERNAME/YOUR_REPO/main/analysis.py
```

**This is the URL you'll submit as your answer!**

## Verifying Your Work

After pushing, you can verify:

1. **View on GitHub:**
   ```
   https://github.com/24f1002416/marp-presentation/blob/main/analysis.py
   ```

2. **View Raw:**
   ```
   https://raw.githubusercontent.com/24f1002416/marp-presentation/main/analysis.py
   ```

3. **Run Remotely:**
   ```bash
   uvx marimo edit https://raw.githubusercontent.com/24f1002416/marp-presentation/main/analysis.py
   ```

## What Makes This Different from Jupyter?

| Feature | Marimo | Jupyter |
|---------|--------|---------|
| **Execution** | Reactive (automatic) | Manual |
| **Cell Order** | Guaranteed correct | Can run out of order |
| **Hidden State** | Impossible | Common issue |
| **File Format** | Pure Python (.py) | JSON (.ipynb) |
| **Git Friendly** | Yes | Difficult |
| **Reproducibility** | Always | Sometimes |

## Requirements Met

✅ Email in comments: Line 8
✅ Variable dependencies: Cells 2→3→4,5,6 and Cells 2→7
✅ Interactive slider: Cell 2 (`sample_size_slider`)
✅ Dynamic markdown: Cells 3, 4, 6, 7 (all update based on slider)
✅ Data flow documentation: Comments in each cell + Cell 8

## Troubleshooting

### "marimo not found"
```bash
pip install marimo
```

### "Module not found: numpy/pandas"
```bash
pip install numpy pandas matplotlib
```

### Can't open browser
```bash
# Run with --no-browser flag
marimo edit analysis.py --no-browser

# Then manually open the URL shown in terminal
```

### Port already in use
```bash
# Use a different port
marimo edit analysis.py --port 8081
```

## Contact

**Author:** 24f1002416@ds.study.iitm.ac.in

## Additional Resources

- [Marimo Documentation](https://docs.marimo.io)
- [Marimo Gallery](https://marimo.io/gallery)
- [GitHub Repository](https://github.com/marimo-team/marimo)
