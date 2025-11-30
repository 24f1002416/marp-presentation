# Marp Product Documentation Presentation

A professional technical documentation presentation created with Marp (Markdown Presentation Ecosystem).

## Features Included

✅ **Email**: 24f1002416@ds.study.iitm.ac.in included in presentation
✅ **Custom Theme**: Gaia theme with custom CSS styling
✅ **Page Numbers**: Enabled with `paginate: true`
✅ **Background Images**: Multiple slides with background images
✅ **Custom Styling**: Marp directives for colors, backgrounds, and layouts
✅ **Mathematical Equations**: Algorithm complexity formulas using KaTeX

## Requirements

You need to install Marp CLI to build and preview the presentation:

```bash
# Install Marp CLI globally
npm install -g @marp-team/marp-cli

# Or use npx without installing
npx @marp-team/marp-cli@latest
```

## Local Testing

### Option 1: Using Marp CLI

```bash
# Preview in browser (with live reload)
marp -s slides.md

# Or directly open HTML
marp slides.md -o slides.html
# Then open slides.html in your browser
```

### Option 2: Using VS Code

1. Install the "Marp for VS Code" extension
2. Open `slides.md` in VS Code
3. Press `Ctrl+Shift+V` to preview
4. Or click the preview icon in the top right

## Export to Different Formats

```bash
# Export to HTML
marp slides.md -o slides.html

# Export to PDF
marp slides.md --pdf

# Export to PowerPoint
marp slides.md --pptx

# Export to images
marp slides.md --images png
```

## Publishing to GitHub

### Step 1: Create a GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click '+' → 'New repository'
3. Name your repository (e.g., `marp-presentation` or `Week8GA_TDS`)
4. Make it **Public**
5. DO NOT initialize with README
6. Click 'Create repository'

### Step 2: Push Your Code

Open terminal in this directory and run:

```bash
# Initialize git repository
git init

# Add the slides file
git add slides.md MARP_README.md

# Commit
git commit -m "Add Marp product documentation presentation"

# Add remote (replace USERNAME and REPO)
git remote add origin https://github.com/USERNAME/REPO.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 3: Get the Raw GitHub URL

After pushing, your raw GitHub URL will be:

```
https://raw.githubusercontent.com/USERNAME/REPO/main/slides.md
```

Replace:
- `USERNAME` with your GitHub username
- `REPO` with your repository name

**Example:**
```
https://raw.githubusercontent.com/johndoe/marp-presentation/main/slides.md
```

## Presentation Content

The presentation covers:

1. **Introduction** - Software architecture principles
2. **Algorithm Analysis** - Time and space complexity with mathematical formulas
3. **Code Examples** - Python and JavaScript code snippets
4. **Performance Metrics** - System monitoring and optimization
5. **Design Patterns** - Common software patterns
6. **Security** - Best practices and encryption
7. **API Design** - RESTful API guidelines
8. **Testing** - Comprehensive testing strategies
9. **Microservices** - Architecture and communication

## Slide Features Demonstrated

- **Custom Theme**: Gaia with gradient backgrounds
- **Custom CSS**: Styled headers, blockquotes, and code blocks
- **Page Numbers**: Automatic pagination
- **Background Images**: Used in slides 8 and 11
- **Custom Colors**: Different background colors for emphasis
- **Math Equations**: KaTeX rendering for formulas
- **Code Blocks**: Syntax highlighting for Python and JavaScript
- **Tables**: Formatted data tables
- **Directives**: `_backgroundColor`, `_color`, `_class`, `_footer`, etc.

## Mathematical Formulas Included

- Big-O notation: $O(n \log n)$
- Master Theorem: $T(n) = aT(\frac{n}{b}) + f(n)$
- Amortized analysis formulas
- Binary search complexity
- Encryption strength formula

## Navigation

When viewing the HTML presentation:

- **Next Slide**: Arrow Right, Space, or Page Down
- **Previous Slide**: Arrow Left or Page Up
- **First Slide**: Home
- **Last Slide**: End
- **Fullscreen**: F

## Contact

24f1002416@ds.study.iitm.ac.in

## Troubleshooting

### Marp CLI not found
```bash
npm install -g @marp-team/marp-cli
```

### Images not loading
The presentation uses external images from Unsplash. Make sure you have an internet connection.

### PDF export issues
```bash
# Install Chrome/Chromium if needed
marp slides.md --pdf --allow-local-files
```

### GitHub raw URL not working
- Ensure the repository is public
- Wait a few minutes after pushing
- Check the exact path and filename (case-sensitive)
