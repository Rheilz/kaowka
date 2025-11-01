import streamlit as st
import streamlit.components.v1 as components

# Menggabungkan semua HTML, CSS, dan JavaScript dari Graph.html ke dalam satu string
# untuk disuntikkan ke Streamlit menggunakan st.components.v1.html.
# Logika input (Node/Edge Count) akan dipindahkan ke Streamlit Python
# dan kemudian diteruskan ke JavaScript di dalam HTML string.

def graph_page():
    st.title("Visualisasi Graf")
    st.markdown(
        """
        Halaman ini menampilkan visualisasi graf yang dinamis. 
        Silakan masukkan jumlah node dan edge yang diinginkan.
        """
    )
    
    # Pindahkan Input ke Streamlit
    col1, col2 = st.columns(2)
    
    with col1:
        # Input Jumlah Node
        node_count = st.number_input(
            "Masukkan jumlah node", 
            min_value=0, 
            value=5, 
            step=1, 
            key="node_count_input"
        )
    
    with col2:
        # Input Jumlah Edge
        edge_count = st.number_input(
            "Masukkan jumlah edge", 
            min_value=0, 
            value=3, 
            step=1, 
            key="edge_count_input"
        )

    # Judul Graf
    st.header(f"Graf dengan {node_count} Node dan {edge_count} Edge")

    # Kontainer untuk Grafik (akan diisi oleh komponen HTML)
    
    # HTML template dengan semua CSS/JS inline
    html_content = f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
            body {{
                font-family: 'Inter', sans-serif;
                background-color: #f8f8f8;
            }}
            /* Style untuk area graf */
            #networkContainer {{
                width: 100%;
                height: 500px; 
                border: 1px solid #e5e7eb;
                border-radius: 0.5rem;
                background-color: #ffffff;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05); 
                /* Tambahan untuk menampilkan pesan di tengah */
                display: flex;
                align-items: center;
                justify-content: center;
                text-align: center;
            }}
        </style>
    </head>
    <body>
        <div id="networkContainer">
            <!-- Graf akan digambar di sini -->
        </div>

        <script>
            // Data dari Streamlit Python
            const nodeCount = {node_count};
            const edgeCount = {edge_count};
            
            let network = null;

            function displayNoGraphMessage(container) {{
                const message = document.createElement('p');
                message.className = 'text-2xl font-bold text-gray-500 p-4';
                message.textContent = 'Grafik Tidak Tersedia';
                container.appendChild(message);
                
                container.style.backgroundColor = '#ffffff';
                container.style.display = 'flex';
                container.style.alignItems = 'center';
                container.style.justifyContent = 'center';
            }}

            function drawGraph() {{
                const container = document.getElementById('networkContainer');
                
                if (network !== null) {{
                    network.destroy();
                    network = null;
                }}
                
                container.innerHTML = '';
                
                // Periksa kondisi dasar "Grafik Tidak Tersedia"
                if (nodeCount < 1 || edgeCount === 0) {{
                    displayNoGraphMessage(container);
                    return;
                }}

                container.style.display = 'block'; 
                
                // 1. Membuat Node
                const nodes = new vis.DataSet();
                for (let i = 0; i < nodeCount; i++) {{
                    nodes.add({{ 
                        id: i, 
                        label: (i + 1).toString(), 
                        color: {{ background: '#90cdf4', border: '#4c90f0' }} 
                    }});
                }}

                // 2. Membuat Edge secara acak
                const edges = new vis.DataSet();
                let addedEdges = 0;
                const maxPossibleEdges = nodeCount * (nodeCount - 1) / 2; 
                const limit = Math.min(edgeCount, maxPossibleEdges); 
                const existingEdges = new Set(); 
                const maxAttempts = limit * 5; 
                let attempts = 0;

                while (addedEdges < limit && attempts < maxAttempts) {{
                    const from = Math.floor(Math.random() * nodeCount);
                    const to = Math.floor(Math.random() * nodeCount);

                    if (from !== to) {{
                        const edgeKey = from < to ? `${{from}}-${{to}}` : `${{to}}-${{from}}`;
                        
                        if (!existingEdges.has(edgeKey)) {{
                            edges.add({{ from: from, to: to, color: {{ color: '#4a5568' }} }});
                            existingEdges.add(edgeKey);
                            addedEdges++;
                        }}
                    }}
                    attempts++;
                }}
                
                // Logika tambahan: jika tidak semua edge berhasil dibuat (karena limit), tampilkan pesan
                if (addedEdges < edgeCount) {{
                    displayNoGraphMessage(container);
                    return;
                }}

                // 3. Menggambar Graf
                const data = {{ nodes: nodes, edges: edges }};
                
                const options = {{
                    nodes: {{
                        shape: 'circle', size: 20, 
                        font: {{ size: 14, color: '#000000', face: 'Inter' }},
                        borderWidth: 2, shadow: true
                    }},
                    edges: {{
                        width: 2, shadow: true, smooth: {{ enabled: true, type: 'dynamic' }}
                    }},
                    physics: {{
                        stabilization: false, 
                        barnesHut: {{ gravitationalConstant: -15000, centralGravity: 0.3, springConstant: 0.05 }}
                    }},
                    interaction: {{ hover: true, dragNodes: true }}
                }};

                network = new vis.Network(container, data, options);
                
                network.once("afterDrawing", function () {{
                    network.stopSimulation();
                }});
            }}

            window.onload = function() {{
                drawGraph();
            }};
        </script>
    </body>
    </html>
    """

    # Tampilkan komponen HTML/Vis.js di Streamlit
    components.html(html_content, height=600, scrolling=False)
