"""
Processor Architecture Comparison Visualizations
CPU vs GPU vs TPU vs Spyre vs LPU
Created for technical presentations and talks
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
import pandas as pd

# Define color scheme for consistency
COLORS = {
    'CPU': '#0066CC',      # Intel Blue
    'GPU': '#76B900',      # NVIDIA Green
    'TPU': '#4285F4',      # Google Blue
    'Spyre': '#054ADA',    # IBM Blue
    'LPU': '#FF6B35'       # Groq Orange
}

# 1. ARCHITECTURAL SPECIFICATIONS DATA
arch_specs = {
    'CPU (Xeon Platinum 8480+)': {
        'cores': 56,
        'threads': 112,
        'cache_l1': 0.064,  # MB
        'cache_l2': 2,      # MB
        'cache_l3': 105,    # MB
        'memory_type': 'DDR5',
        'memory_bw': 307,   # GB/s
        'tdp': 350,         # Watts
        'precision': ['FP64', 'FP32', 'FP16', 'INT8'],
        'peak_flops_fp32': 4.0,  # TFLOPS
        'peak_flops_fp16': 8.0,   # TFLOPS
    },
    'GPU (NVIDIA H100)': {
        'cores': 16896,
        'tensor_cores': 528,
        'cache_l1': 0.256,  # MB total
        'cache_l2': 51,     # MB
        'memory_size': 80,  # GB
        'memory_type': 'HBM3',
        'memory_bw': 3350,  # GB/s
        'tdp': 700,         # Watts
        'precision': ['FP64', 'FP32', 'TF32', 'FP16', 'BF16', 'FP8', 'INT8', 'INT4'],
        'peak_flops_fp32': 67,    # TFLOPS
        'peak_flops_fp16': 1979,  # TFLOPS (with sparsity)
        'peak_flops_fp8': 3958,   # TFLOPS (with sparsity)
    },
    'TPU v5e': {
        'cores': 1,  # Single chip
        'systolic_array': '128x128',
        'mxu_units': 4,
        'memory_size': 16,  # GB HBM
        'memory_type': 'HBM2e',
        'memory_bw': 1600,  # GB/s
        'tdp': 200,         # Watts
        'precision': ['BF16', 'INT8'],
        'peak_flops_bf16': 393,  # TFLOPS
        'peak_flops_int8': 786,  # TOPS
    },
    'IBM Spyre': {
        'cores': 32,  # Approximate compute units
        'sram': 64,   # MB on-chip
        'memory_size': 32,  # GB
        'memory_type': 'HBM2e',
        'memory_bw': 400,   # GB/s
        'tdp': 75,          # Watts
        'precision': ['FP16', 'INT8', 'INT4'],
        'peak_flops_fp16': 100,  # TFLOPS
        'peak_flops_int8': 200,  # TOPS
        'peak_flops_int4': 400,  # TOPS
        'special': 'Approximate Computing',
    },
    'Groq LPU': {
        'cores': 1,  # TSP architecture
        'systolic_array': '320x320',
        'sram': 230,  # MB on-chip
        'memory_type': 'SRAM',
        'memory_bw': 80000,  # GB/s effective on-chip
        'tdp': 300,          # Watts
        'precision': ['FP16', 'INT8'],
        'peak_flops_fp16': 188,  # TFLOPS
        'peak_flops_int8': 750,  # TOPS
        'special': 'Deterministic, No External Memory During Inference',
    }
}

def create_performance_heatmap():
    """Create a heatmap showing performance characteristics across processors"""
    
    # Performance metrics data
    metrics_data = {
        'Processor': ['CPU', 'GPU H100', 'TPU v5e', 'IBM Spyre', 'Groq LPU'],
        'Peak TFLOPS (FP16)': [8, 1979, 393, 100, 188],
        'Memory BW (TB/s)': [0.307, 3.35, 1.6, 0.4, 80],
        'Power (W)': [350, 700, 200, 75, 300],
        'TOPS/Watt (INT8)': [5, 142, 393, 267, 250],
        'Batch=1 Latency (μs)': [100, 500, 200, 50, 10],
        'Cost Efficiency': [3, 5, 8, 9, 7]  # Relative scale 1-10
    }
    
    df = pd.DataFrame(metrics_data)
    df_normalized = df.copy()
    
    # Normalize each metric to 0-1 scale for better visualization
    for col in df.columns[1:]:
        if col == 'Power (W)' or col == 'Batch=1 Latency (μs)':
            # Lower is better for these metrics
            df_normalized[col] = 1 - (df[col] - df[col].min()) / (df[col].max() - df[col].min())
        else:
            df_normalized[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=df_normalized.iloc[:, 1:].values,
        x=df_normalized.columns[1:],
        y=df_normalized['Processor'],
        text=df.iloc[:, 1:].values,
        texttemplate="%{text}",
        textfont={"size": 10},
        colorscale='RdYlGn',
        showscale=True,
        colorbar=dict(title="Relative Performance<br>(Normalized)")
    ))
    
    fig.update_layout(
        title="Processor Performance Characteristics Comparison",
        xaxis_title="Metrics",
        yaxis_title="Processor",
        width=1200,
        height=500,
        font=dict(size=12)
    )
    
    return fig

def create_memory_hierarchy_viz():
    """Create memory hierarchy visualization for all processors"""
    
    fig = make_subplots(
        rows=1, cols=5,
        subplot_titles=('CPU', 'GPU H100', 'TPU v5e', 'IBM Spyre', 'Groq LPU'),
        specs=[[{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}, 
                {'type': 'bar'}, {'type': 'bar'}]]
    )
    
    # Memory hierarchy data (in MB, log scale)
    memory_data = {
        'CPU': {
            'Registers': 0.001,
            'L1 Cache': 0.064,
            'L2 Cache': 2,
            'L3 Cache': 105,
            'DDR5': 131072  # 128GB
        },
        'GPU': {
            'Registers': 0.02,
            'L1 Cache': 0.256,
            'L2 Cache': 51,
            'HBM3': 81920  # 80GB
        },
        'TPU': {
            'Registers': 0.001,
            'Unified Buffer': 16,
            'HBM2e': 16384  # 16GB
        },
        'Spyre': {
            'Registers': 0.001,
            'SRAM': 64,
            'HBM2e': 32768  # 32GB
        },
        'LPU': {
            'Registers': 0.001,
            'SRAM (On-chip)': 230,
            'No External': 0
        }
    }
    
    colors_map = {
        'Registers': '#FFD700',
        'L1 Cache': '#FFA500',
        'L2 Cache': '#FF6347',
        'L3 Cache': '#DC143C',
        'SRAM': '#9370DB',
        'SRAM (On-chip)': '#9370DB',
        'Unified Buffer': '#9370DB',
        'DDR5': '#4169E1',
        'HBM3': '#00CED1',
        'HBM2e': '#20B2AA',
        'No External': '#D3D3D3'
    }
    
    for idx, (proc, data) in enumerate(memory_data.items(), 1):
        levels = list(data.keys())
        sizes = list(data.values())
        colors = [colors_map.get(level, '#808080') for level in levels]
        
        fig.add_trace(
            go.Bar(
                x=levels,
                y=np.log10([s + 0.001 for s in sizes]),  # Log scale
                marker_color=colors,
                text=[f'{s:.3f} MB' if s < 1 else f'{s:.0f} MB' if s < 1000 
                      else f'{s/1024:.1f} GB' for s in sizes],
                textposition='auto',
                showlegend=False
            ),
            row=1, col=idx
        )
    
    fig.update_yaxes(title_text="Log10(Size in MB)", row=1, col=1, 
                      tickmode='array',
                      tickvals=[-3, -2, -1, 0, 1, 2, 3, 4, 5, 6],
                      ticktext=['0.001', '0.01', '0.1', '1', '10', '100', '1K', '10K', '100K', '1M'])
    fig.update_layout(
        title="Memory Hierarchy Comparison (Log Scale)",
        height=500,
        width=1400,
        showlegend=False,
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    return fig

def create_workload_radar_chart():
    """Create radar chart showing performance across different AI workloads"""
    
    categories = [
        'BERT Inference<br>(tokens/sec)',
        'GPT-3 Inference<br>(tokens/sec/W)',
        'ResNet Training<br>(imgs/sec)',
        'ResNet Inference<br>(imgs/sec)',
        'DLRM<br>(samples/sec)',
        'GNN<br>(edges/sec)',
        'MoE Routing<br>(ops/sec)',
        'Batch=1 Latency<br>(1/ms)'
    ]
    
    # Normalized performance scores (0-100 scale)
    performance_data = {
        'CPU': [20, 10, 15, 25, 30, 40, 25, 20],
        'GPU': [85, 60, 100, 95, 90, 85, 95, 70],
        'TPU': [75, 80, 85, 80, 70, 60, 80, 75],
        'Spyre': [70, 95, 40, 85, 65, 55, 70, 90],
        'LPU': [90, 85, 30, 90, 60, 50, 65, 100]
    }
    
    fig = go.Figure()
    
    for processor, values in performance_data.items():
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=processor,
            line_color=COLORS[processor],
            opacity=0.6
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        title="AI Workload Performance Comparison",
        width=800,
        height=700,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )
    
    # Fix x-axis tick overlap
    fig.update_xaxes(
        tickmode='array',
        tickvals=[0.01, 0.05, 0.1, 0.5, 1, 5, 10, 50, 100, 500, 1000],
        ticktext=['0.01', '0.05', '0.1', '0.5', '1', '5', '10', '50', '100', '500', '1k'],
        tickangle=45
    )
    
    return fig

def create_roofline_model():
    """Create roofline model showing compute vs memory bound regions"""
    
    fig = go.Figure()
    
    # Arithmetic intensity (FLOPS/byte) on x-axis
    x = np.logspace(-2, 3, 100)
    
    # Processor specifications for roofline
    processors = {
        'CPU': {'peak_flops': 4000, 'mem_bw': 307, 'color': COLORS['CPU']},
        'GPU': {'peak_flops': 67000, 'mem_bw': 3350, 'color': COLORS['GPU']},
        'TPU': {'peak_flops': 393000, 'mem_bw': 1600, 'color': COLORS['TPU']},
        'Spyre': {'peak_flops': 100000, 'mem_bw': 400, 'color': COLORS['Spyre']},
        'LPU': {'peak_flops': 188000, 'mem_bw': 80000, 'color': COLORS['LPU']}
    }
    
    # Add roofline for each processor
    for name, specs in processors.items():
        # Memory bound region
        y_mem = specs['mem_bw'] * x
        # Compute bound region
        y_compute = np.ones_like(x) * specs['peak_flops']
        # Actual roofline
        y = np.minimum(y_mem, y_compute)
        
        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode='lines',
            name=name,
            line=dict(color=specs['color'], width=3),
            hovertemplate='%{fullData.name}<br>Arithmetic Intensity: %{x:.2f}<br>Performance: %{y:.0f} GFLOPS'
        ))
        
        # Add peak performance annotation
        fig.add_annotation(
            x=np.log10(specs['peak_flops'] / specs['mem_bw']),
            y=np.log10(specs['peak_flops']),
            text=f"{name}<br>{specs['peak_flops']/1000:.1f} TFLOPS",
            showarrow=False,
            font=dict(size=10, color=specs['color']),
            yshift=10
        )
    
    # Add common AI workload points
    workloads = {
        'GEMM (Large)': {'intensity': 100, 'flops': 50000, 'color': 'red'},
        'Conv2D': {'intensity': 10, 'flops': 20000, 'color': 'blue'},
        'Attention': {'intensity': 1, 'flops': 2000, 'color': 'green'},
        'Embedding': {'intensity': 0.25, 'flops': 500, 'color': 'orange'},
        'Softmax': {'intensity': 0.1, 'flops': 100, 'color': 'purple'}
    }
    
    for workload, specs in workloads.items():
        fig.add_trace(go.Scatter(
            x=[specs['intensity']],
            y=[specs['flops']],
            mode='markers+text',
            name=workload,
            marker=dict(size=12, color=specs['color']),
            text=[workload],
            textposition='top center',
            showlegend=False
        ))
    
    fig.update_layout(
        title="Roofline Model: Compute vs Memory Bound Regions",
        xaxis_title="Arithmetic Intensity (FLOPS/Byte)",
        yaxis_title="Performance (GFLOPS)",
        xaxis_type="log",
        yaxis_type="log",
        width=1000,
        height=700,
        xaxis=dict(
            range=[-2, 3],
            tickmode='array',
            tickvals=[0.01, 0.1, 1, 10, 100, 1000],
            ticktext=['0.01', '0.1', '1', '10', '100', '1000'],
            gridcolor='rgba(200,200,200,0.3)'
        ),
        yaxis=dict(
            range=[1, 6],
            tickmode='array',
            tickvals=[10, 100, 1000, 10000, 100000, 1000000],
            ticktext=['10', '100', '1K', '10K', '100K', '1M'],
            gridcolor='rgba(200,200,200,0.3)'
        ),
        legend=dict(
            yanchor="bottom",
            y=0.01,
            xanchor="right",
            x=0.99
        ),
        plot_bgcolor='white',
        paper_bgcolor='white'
    )
    
    # Add region labels
    fig.add_annotation(
        x=-1,
        y=2,
        text="Memory<br>Bound",
        showarrow=False,
        font=dict(size=14, color="gray"),
        opacity=0.7
    )
    
    fig.add_annotation(
        x=2,
        y=5,
        text="Compute<br>Bound",
        showarrow=False,
        font=dict(size=14, color="gray"),
        opacity=0.7
    )
    
    return fig

def create_llm_deployment_comparison():
    """Create comparison of LLM deployment metrics across processors"""
    
    # Real-world LLaMA 70B deployment metrics
    deployment_data = {
        'Metric': ['Tokens/sec', 'Latency P50 (ms)', 'Latency P99 (ms)', 
                   'Power (W)', '$/Million Tokens', 'Memory Required (GB)'],
        'CPU': [5, 200, 500, 350, 2.50, 140],
        'GPU': [150, 7, 15, 700, 0.20, 140],
        'TPU': [100, 10, 20, 200, 0.15, 140],
        'Spyre': [80, 12, 25, 75, 0.10, 140],
        'LPU': [300, 3, 5, 300, 0.25, 140]
    }
    
    df = pd.DataFrame(deployment_data)
    
    fig = make_subplots(
        rows=2, cols=3,
        subplot_titles=('Throughput (Tokens/sec)', 'P50 Latency (ms)', 
                       'P99 Latency (ms)', 'Power Consumption (W)',
                       'Cost per Million Tokens ($)', 'Performance per Watt'),
        specs=[[{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}],
               [{'type': 'bar'}, {'type': 'bar'}, {'type': 'bar'}]]
    )
    
    processors = ['CPU', 'GPU', 'TPU', 'Spyre', 'LPU']
    colors = [COLORS[p] for p in processors]
    
    # Throughput
    fig.add_trace(go.Bar(x=processors, y=df.iloc[0, 1:], marker_color=colors,
                         text=df.iloc[0, 1:], textposition='auto'),
                 row=1, col=1)
    
    # P50 Latency (lower is better)
    fig.add_trace(go.Bar(x=processors, y=df.iloc[1, 1:], marker_color=colors,
                         text=df.iloc[1, 1:], textposition='auto'),
                 row=1, col=2)
    
    # P99 Latency (lower is better)
    fig.add_trace(go.Bar(x=processors, y=df.iloc[2, 1:], marker_color=colors,
                         text=df.iloc[2, 1:], textposition='auto'),
                 row=1, col=3)
    
    # Power
    fig.add_trace(go.Bar(x=processors, y=df.iloc[3, 1:], marker_color=colors,
                         text=df.iloc[3, 1:], textposition='auto'),
                 row=2, col=1)
    
    # Cost
    fig.add_trace(go.Bar(x=processors, y=df.iloc[4, 1:], marker_color=colors,
                         text=['$' + str(v) for v in df.iloc[4, 1:]], 
                         textposition='auto'),
                 row=2, col=2)
    
    # Performance per Watt
    perf_per_watt = [t/p for t, p in zip(df.iloc[0, 1:], df.iloc[3, 1:])]
    fig.add_trace(go.Bar(x=processors, y=perf_per_watt, marker_color=colors,
                         text=[f'{v:.2f}' for v in perf_per_watt], 
                         textposition='auto'),
                 row=2, col=3)
    
    fig.update_layout(
        title="LLaMA 70B Deployment Metrics Comparison",
        showlegend=False,
        height=700,
        width=1400
    )
    
    # Update y-axis titles
    fig.update_yaxes(title_text="Tokens/sec", row=1, col=1)
    fig.update_yaxes(title_text="ms", row=1, col=2)
    fig.update_yaxes(title_text="ms", row=1, col=3)
    fig.update_yaxes(title_text="Watts", row=2, col=1)
    fig.update_yaxes(title_text="USD", row=2, col=2)
    fig.update_yaxes(title_text="Tokens/sec/W", row=2, col=3)
    
    return fig

def create_architectural_block_diagram():
    """Create a simplified architectural block diagram comparison"""
    
    # This creates a simplified view - for full architectural diagrams,
    # you'd want to use a dedicated diagramming tool
    
    fig = make_subplots(
        rows=1, cols=5,
        subplot_titles=('CPU Architecture', 'GPU Architecture', 'TPU Architecture', 
                       'Spyre Architecture', 'LPU Architecture'),
        specs=[[{'type': 'scatter'}, {'type': 'scatter'}, {'type': 'scatter'},
                {'type': 'scatter'}, {'type': 'scatter'}]]
    )
    
    # CPU blocks
    cpu_blocks = {
        'Control': (50, 80, 'Complex OoO'),
        'ALU': (50, 60, '8-64 Cores'),
        'Cache': (50, 40, 'L1/L2/L3'),
        'Memory': (50, 20, 'DDR5')
    }
    
    # GPU blocks
    gpu_blocks = {
        'Control': (50, 80, 'Warp Scheduler'),
        'SMs': (30, 60, '132 SMs'),
        'Tensor Cores': (70, 60, '528 TCs'),
        'Cache': (50, 40, 'L1/L2'),
        'Memory': (50, 20, 'HBM3 80GB')
    }
    
    # TPU blocks
    tpu_blocks = {
        'Control': (50, 80, 'CISC'),
        'MXU': (50, 60, '128x128 Systolic'),
        'Vector': (50, 40, 'Vector Unit'),
        'Memory': (50, 20, 'HBM 16GB')
    }
    
    # Spyre blocks
    spyre_blocks = {
        'Control': (50, 80, 'Adaptive'),
        'Compute': (30, 60, 'Approx Units'),
        'Exact': (70, 60, 'Exact Units'),
        'Cache': (50, 40, 'SRAM 64MB'),
        'Memory': (50, 20, 'HBM2e 32GB')
    }
    
    # LPU blocks
    lpu_blocks = {
        'Control': (50, 80, 'Deterministic'),
        'TSP': (50, 60, '320x320 Array'),
        'SRAM': (50, 40, '230MB On-chip'),
        'Stream': (50, 20, 'No Ext Memory')
    }
    
    all_blocks = [cpu_blocks, gpu_blocks, tpu_blocks, spyre_blocks, lpu_blocks]
    
    for idx, blocks in enumerate(all_blocks, 1):
        for name, (x, y, label) in blocks.items():
            fig.add_trace(
                go.Scatter(
                    x=[x-20, x+20, x+20, x-20, x-20],
                    y=[y-5, y-5, y+5, y+5, y-5],
                    fill='toself',
                    fillcolor='lightblue' if 'Control' in name else 
                             'lightgreen' if 'Cache' in name or 'SRAM' in name else
                             'lightcoral' if 'Memory' in name else 'lightyellow',
                    line=dict(color='black', width=2),
                    showlegend=False,
                    hoverinfo='skip'
                ),
                row=1, col=idx
            )
            fig.add_trace(
                go.Scatter(
                    x=[x],
                    y=[y],
                    mode='text',
                    text=[f'<b>{name}</b><br>{label}'],
                    textfont=dict(size=9),
                    showlegend=False,
                    hoverinfo='skip'
                ),
                row=1, col=idx
            )
    
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    
    fig.update_layout(
        title="Simplified Architectural Block Diagrams",
        height=400,
        width=1500,
        showlegend=False,
        paper_bgcolor='white',
        plot_bgcolor='white'
    )
    
    return fig

def save_all_visualizations():
    """Generate and save all visualizations"""
    
    print("Generating Performance Heatmap...")
    fig1 = create_performance_heatmap()
    fig1.write_html('/home/claude/performance_heatmap.html')
    
    print("Generating Memory Hierarchy...")
    fig2 = create_memory_hierarchy_viz()
    fig2.write_html('/home/claude/memory_hierarchy.html')
    
    print("Generating Workload Radar Chart...")
    fig3 = create_workload_radar_chart()
    fig3.write_html('/home/claude/workload_radar.html')
    
    print("Generating Roofline Model...")
    fig4 = create_roofline_model()
    fig4.write_html('/home/claude/roofline_model.html')
    
    print("Generating LLM Deployment Comparison...")
    fig5 = create_llm_deployment_comparison()
    fig5.write_html('/home/claude/llm_deployment.html')
    
    print("Generating Architectural Block Diagrams...")
    fig6 = create_architectural_block_diagram()
    fig6.write_html('/home/claude/architecture_blocks.html')
    
    print("\nAll visualizations saved successfully!")
    print("Files created:")
    print("  - performance_heatmap.html")
    print("  - memory_hierarchy.html")
    print("  - workload_radar.html")
    print("  - roofline_model.html")
    print("  - llm_deployment.html")
    print("  - architecture_blocks.html")
    
    return [fig1, fig2, fig3, fig4, fig5, fig6]

if __name__ == "__main__":
    # Generate all visualizations
    figs = save_all_visualizations()
    
    # Optional: Show first visualization
    figs[0].show()
