# Quick Start Guide

## Viewing the Visualizations

### 1. Standalone Dashboard (Recommended)
Open `visualizations/processor_comparison_standalone.html` in your browser. This contains all visualizations in one page with no external dependencies.

### 2. For Presentations
Open `visualizations/processor_presentation_mode.html` for a slide-based presentation format.

**Controls:**
- **→** Next slide
- **←** Previous slide
- **Space** Toggle auto-play
- **ESC** Exit fullscreen

### 3. Individual Charts
Each HTML file in the `visualizations/` folder can be opened independently:
- `performance_heatmap.html` - Overall performance comparison
- `roofline_model.html` - Compute vs memory bandwidth analysis
- `memory_hierarchy.html` - Cache and memory structure
- `llm_deployment.html` - Real-world LLM performance

## Regenerating Visualizations

```bash
# Install dependencies
pip install -r requirements.txt

# Generate all visualizations
python processor_comparison_viz.py

# Output will be saved as HTML files
```

## Customization Examples

### Adding a New Processor

Edit `processor_comparison_viz.py`:

```python
# Add to COLORS dictionary
COLORS = {
    'CPU': '#0066CC',
    'GPU': '#76B900',
    'TPU': '#4285F4',
    'Spyre': '#054ADA',
    'LPU': '#FF6B35',
    'NewChip': '#YOUR_COLOR'  # Add your processor
}

# Add specifications
arch_specs = {
    'NewChip': {
        'cores': 100,
        'memory_bw': 500,  # GB/s
        'tdp': 150,        # Watts
        'peak_flops_fp16': 200,  # TFLOPS
        # ... more specs
    }
}
```

### Modifying Chart Styles

Edit any HTML file's `<style>` section:

```css
/* Change color scheme */
body {
    background: linear-gradient(135deg, #your-color1 0%, #your-color2 100%);
}

/* Adjust chart sizes */
#performance-chart {
    width: 1200px;
    height: 600px;
}
```

## Embedding in Presentations

### For PowerPoint/Keynote
1. Take screenshots using browser developer tools
2. Or export as PDF: Print → Save as PDF

### For Web Presentations
Embed directly using iframe:

```html
<iframe src="processor_comparison_standalone.html" 
        width="1200" 
        height="800"
        frameborder="0">
</iframe>
```

### For Jupyter Notebooks
```python
from IPython.display import IFrame
IFrame('visualizations/processor_comparison_standalone.html', 
       width=1200, 
       height=800)
```

## Tips for Different Audiences

### Technical Audience
- Focus on the **Roofline Model** to explain architectural trade-offs
- Use **Memory Hierarchy** to discuss bandwidth bottlenecks
- Show specific **FLOPS/Watt** metrics

### Business Audience
- Start with **Cost per Million Tokens** comparison
- Emphasize **Power Efficiency** for TCO discussions
- Use **LLM Deployment** metrics for ROI calculations

### General Audience
- Begin with the **animated presentation mode**
- Use simple **bar charts** for performance comparison
- Explain with **real-world analogies** (included in tooltips)
