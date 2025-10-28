# 🖥️ Processor Architecture Comparison: CPU vs GPU vs TPU vs Spyre vs LPU

A comprehensive visualization suite comparing modern AI processor architectures, featuring real performance metrics, architectural details, and deployment benchmarks.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![D3.js](https://img.shields.io/badge/D3.js-v7-orange)
![Plotly](https://img.shields.io/badge/Plotly-v6.3-purple)

## 📋 Overview

This repository contains interactive visualizations and analysis tools for comparing five major processor architectures used in AI/ML workloads:

- **CPU**: Intel Xeon Platinum 8480+ (56 cores, DDR5)
- **GPU**: NVIDIA H100 (16,896 CUDA cores, 528 Tensor Cores)
- **TPU**: Google TPU v5e (128×128 systolic array)
- **IBM Spyre**: Approximate computing accelerator (INT4/8/FP16)
- **Groq LPU**: Language Processing Unit (230MB on-chip SRAM)

## 🚀 Quick Start

### Option 1: View Online (Easiest)
Simply open any of the HTML files in the `visualizations/` folder in your browser.

### Option 2: Run Python Scripts
```bash
# Install dependencies
pip install plotly pandas numpy

# Generate all visualizations
python processor_comparison_viz.py
```

## 📊 Visualizations

### Interactive Dashboards

#### 1. **Standalone Dashboard** (`processor_comparison_standalone.html`)
The most reliable and comprehensive visualization with all charts in one interface:
- Performance metrics comparison
- Roofline model analysis
- Memory hierarchy visualization
- Real-time metric switching

#### 2. **Full Interactive Dashboard** (`processor_comparison_dashboard.html`)
Advanced D3.js dashboard featuring:
- Animated performance comparisons
- Interactive roofline model
- Memory hierarchy analysis
- LLM deployment metrics
- Architectural features matrix

#### 3. **Presentation Mode** (`processor_presentation_mode.html`)
Perfect for talks and presentations:
- 10 animated slides
- Keyboard navigation (arrows + spacebar)
- Auto-play functionality
- Progressive reveal animations
- TED talk-style design

### Individual Plotly Charts

- **Performance Heatmap** - Normalized performance across all metrics
- **Memory Hierarchy** - Log-scale visualization of cache/memory levels
- **Workload Radar** - AI workload performance comparison
- **Roofline Model** - Arithmetic intensity vs performance analysis
- **LLM Deployment** - Real-world LLaMA 70B benchmarks
- **Architecture Blocks** - Simplified architectural diagrams

## 📈 Key Metrics Compared

### Performance Specifications

| Processor | Peak TFLOPS (FP16) | Memory BW | Power | Architecture |
|-----------|-------------------|-----------|-------|--------------|
| CPU | 8 | 307 GB/s | 350W | 56 cores, AVX-512 |
| GPU H100 | 1,979 | 3.35 TB/s | 700W | 16,896 CUDA cores |
| TPU v5e | 393 | 1.6 TB/s | 200W | 128×128 systolic |
| IBM Spyre | 100 | 400 GB/s | 75W | Approximate compute |
| Groq LPU | 188 | 80 TB/s* | 300W | Deterministic, no cache |

*Effective on-chip bandwidth

### LLaMA 70B Deployment Performance

| Processor | Tokens/sec | P50 Latency | Cost/M tokens |
|-----------|------------|-------------|---------------|
| CPU | 5 | 200ms | $2.50 |
| GPU H100 | 150 | 7ms | $0.20 |
| TPU v5e | 100 | 10ms | $0.15 |
| IBM Spyre | 80 | 12ms | $0.10 |
| Groq LPU | 300 | 3ms | $0.25 |

## 🎯 Use Cases

### Best Processor for Each Workload

- **Training Large Models**: GPU (H100) - Maximum parallelism and tensor cores
- **Cloud-Scale Inference**: TPU - Best performance per dollar
- **Enterprise AI**: IBM Spyre - Power efficient, approximate computing
- **Real-time LLM**: Groq LPU - Lowest latency, deterministic
- **General Purpose**: CPU - Flexibility and complex control flow

## 🎮 Interactive Features

- **Dynamic Metric Selection**: Switch between performance metrics in real-time
- **Hover Tooltips**: Detailed information on hover
- **Animated Transitions**: Smooth animations for data updates
- **Responsive Design**: Works on all screen sizes
- **Keyboard Navigation**: Arrow keys and spacebar in presentation mode

## 📁 Repository Structure

```
processor-architecture-comparison/
├── README.md                           # This file
├── LICENSE                             # MIT License
├── processor_comparison_viz.py         # Python script for Plotly visualizations
├── requirements.txt                    # Python dependencies
└── visualizations/
    ├── processor_comparison_standalone.html    # Main standalone dashboard
    ├── processor_comparison_dashboard.html     # Full D3.js dashboard
    ├── processor_presentation_mode.html        # Presentation slides
    ├── performance_heatmap.html               # Plotly heatmap
    ├── memory_hierarchy.html                   # Memory comparison
    ├── workload_radar.html                    # Workload performance
    ├── roofline_model.html                    # Roofline analysis
    ├── llm_deployment.html                    # LLM benchmarks
    └── architecture_blocks.html               # Architecture diagrams
```

## 🛠️ Technical Details

### Architectural Innovations

**CPU (x86)**
- Out-of-order execution
- Complex branch prediction
- Large cache hierarchies
- SIMD vectorization (AVX-512)

**GPU (CUDA)**
- SIMT execution model
- Tensor Cores for matrix ops
- High bandwidth memory (HBM3)
- Thousands of simple cores

**TPU (ASIC)**
- Systolic array architecture
- BFloat16 native support
- Optimized for TensorFlow
- Matrix multiply units (MXUs)

**IBM Spyre**
- Approximate computing
- Mixed precision (INT4/8/FP16)
- Energy proportional design
- Enterprise integration

**Groq LPU (TSP)**
- Temporal Streaming Processor
- No speculation or caches
- Deterministic execution
- Software-scheduled

### Data Sources

- Performance metrics from official specifications
- MLPerf benchmarks where available
- Published papers and technical documentation
- Real-world deployment data

## 🎨 Customization

### Modifying Visualizations

1. **Colors**: Edit the `COLORS` dictionary in any file
2. **Data**: Update metrics in the data objects
3. **Styling**: Modify CSS in the `<style>` sections
4. **Charts**: Add new chart types in the JavaScript/Python code

### Adding New Processors

1. Add processor data to the relevant data structures
2. Update color scheme
3. Regenerate visualizations

## 📝 Usage for Presentations

### For Podcasts
- Use the **standalone dashboard** for live demos
- Switch between metrics dynamically during discussion
- Reference specific benchmarks from the data

### For TED Talks
- Use **presentation mode** with auto-play
- 5-second intervals between slides
- Keyboard shortcuts for manual control
- Animated reveals for impact

### For Technical Audiences
- Focus on the **roofline model** for architectural insights
- Use **memory hierarchy** to explain bottlenecks
- Show real **LLM deployment metrics**

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Add new processor architectures
- Update performance metrics
- Improve visualizations
- Fix bugs or enhance features

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Performance data from NVIDIA, Google, IBM, Intel, and Groq
- Visualization libraries: D3.js and Plotly
- Inspired by the roofline model from Berkeley

## 📧 Contact

Created by Manav Majmudar (VP & CTO, IBM Canada)

For questions or collaborations, feel free to reach out or open an issue.

---

**Note**: Performance metrics are based on published specifications and benchmarks as of October 2024. Actual performance may vary based on workload, configuration, and environmental factors.
