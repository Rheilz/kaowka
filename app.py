import streamlit as st
import networkx as nx
import random
import streamlit.components.v1 as components # Digunakan untuk menyuntikkan HTML/Vis.js

# --- Konfigurasi dan Konstanta Halaman ---
PAGE_GRAPH = "Visualisasi Graf (Graph.html)"
PAGE_ABOUT = "Biodata Tim (About1.html)"
PAGE_KONEKSI = "Peta Koneksi"

# Mengatur konfigurasi dasar halaman
st.set_page_config(
    page_title="Integrasi Aplikasi Pendidikan",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- FUNGSI CSS KUSTOM ---
def apply_custom_css():
    st.markdown(f"""
        <style>
            /* Mengatur ulang body Streamlit untuk mencocokkan font dan latar belakang */
            .stApp {{
                font-family: 'Inter', sans-serif;
                background-color: #f8f8f8;
            }}
            .header-bg {{
                background-color: #0d3463;
                color: white;
            }}
            /* Gaya kartu tim */
            .team-card {{
                padding: 1.5rem;
                background-color: white;
                border-radius: 0.75rem;
                box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
                transition: box-shadow 0.3s;
                text-align: center;
                margin: 10px;
                width: 100%;
            }}
            .team-circle-img {{
                width: 150px;
                height: 150px;
                object-fit: cover;
                border-radius: 50%;
                border: 4px solid #ffffff;
                box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
                margin: 0 auto;
                display: block;
            }}
            .section-divider {{
                height: 4px;
                background-color: #10b981;
                width: 6rem;
                border-radius: 9999px;
                margin-bottom: 1.5rem;
            }}
            /* Agar visualisasi graf Vis.js punya ukuran */
            #vis_network {{
                height: 600px;
                border: 1px solid #ccc;
                border-radius: 8px;
                background-color: #fff;
            }}
        </style>
    """, unsafe_allow_html=True)

# --- LOGIKA VISUALISASI GRAF BARU (Menggunakan String HTML/Vis.js) ---

def generate_vis_js_html(node_count: int, edge_count: int) -> str:
    """
    Membuat kode HTML yang berisi data Node dan Edge serta kode JavaScript Vis.js
    untuk merender graf secara interaktif.
    """
    if node_count < 1:
        return "<p>Masukkan jumlah node yang valid.</p>"

    # 1. Buat Graf menggunakan NetworkX (untuk logika pembuatan data)
    G = nx.Graph()
    for i in range(1, node_count + 1):
        G.add_node(i)

    added_edges = 0
    existing_edges = set()
    max_possible_edges = node_count * (node_count - 1) // 2
    limit = min(edge_count, max_possible_edges)

    attempts = 0
    while added_edges < limit and attempts < (limit * 5 + 10):
        from_node = random.randint(1, node_count)
        to_node = random.randint(1, node_count)
        if from_node != to_node:
            edge_key = tuple(sorted((from_node, to_node)))
            if edge_key not in existing_edges:
                G.add_edge(from_node, to_node)
                existing_edges.add(edge_key)
                added_edges += 1
        attempts += 1
    
    # 2. Konversi Data NetworkX ke format Vis.js
    vis_nodes = []
    vis_edges = []
    
    # Node Styling (sesuai About1.html)
    node_style = {
        'size': 20,
        'color': {'background': '#90cdf4', 'border': '#4c90f0'},
        'borderWidth': 2,
        'shadow': True
    }
    
    for node in G.nodes():
        vis_nodes.append({
            'id': node, 
            'label': str(node), 
            **node_style
        })

    # Edge Styling (sesuai Graph.html)
    edge_style = {
        'width': 2,
        'shadow': True,
        'color': '#4a5568'
    }

    for u, v in G.edges():
        vis_edges.append({
            'from': u, 
            'to': v,
            **edge_style
        })

    # 3. Masukkan Data ke dalam Template HTML Vis.js
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>Vis.js Graph</title>
        <!-- Load Vis.js -->
        <script type="text/javascript" src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
    </head>
    <body>
        <div id="vis_network"></div>

        <script type="text/javascript">
            const nodes = new vis.DataSet({vis_nodes});
            const edges = new vis.DataSet({vis_edges});
            
            const data = {{ nodes: nodes, edges: edges }};
            const container = document.getElementById('vis_network');

            const options = {{
                nodes: {{
                    shape: 'dot',
                    font: {{ color: '#000000', face: 'Inter' }},
                }},
                edges: {{
                    smooth: {{
                        enabled: true,
                        type: 'dynamic'
                    }},
                    color: {{ inherit: false }}
                }},
                physics: {{
                    # Mengaktifkan fisika (interaktif)
                    stabilization: true,
                    barnesHut: {{
                        gravitationalConstant: -15000,
                        centralGravity: 0.3,
                        springConstant: 0.05
                    }}
                }},
                interaction: {{
                    hover: true,
                    dragNodes: true 
                }}
            }};

            let network = new vis.Network(container, data, options);
            
            // Hentikan fisika setelah stabilisasi awal
            network.once("afterDrawing", function () {{
                network.stopSimulation();
            }});
        </script>
    </body>
    </html>
    """
    return html_content, added_edges

def graph_page():
    st.markdown('<h1 class="text-4xl font-extrabold text-gray-900 mb-8 tracking-tight">Visualisasi Graf (Interaktif)</h1>', unsafe_allow_html=True)
    st.markdown('<p class="text-gray-600 mb-6">Buat graf acak. Graf di bawah ini interaktif (bisa digeser dan di-zoom).</p>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        node_input = st.number_input(
            "Jumlah Node (Simpul)",
            min_value=1,
            value=10,
            step=1,
            key='graph_node_count'
        )

    with col2:
        edge_input = st.number_input(
            "Jumlah Edge (Tepi)",
            min_value=0,
            value=15,
            step=1,
            key='graph_edge_count'
        )
    
    if node_input > 0:
        # Panggil fungsi generator HTML
        html_code, added_edges = generate_vis_js_html(node_input, edge_input)

        st.markdown(f"**Visualisasi:** {node_input} Node dan {added_edges} Edge (Maks: {node_input * (node_input - 1) // 2})", unsafe_allow_html=True)
        
        # Suntikkan HTML (Vis.js) ke Streamlit
        components.html(html_code, height=600)
    else:
        st.warning("Silakan masukkan jumlah node yang valid.")


# --- LOGIKA HALAMAN BIODATA TIM ---

def about_page():
    # Data Anggota Tim (Menggunakan gambar yang Anda berikan jika ada)
    team_data = [
        {"name": "Rheina Ethelion", "role": "Actuarial Science", "img_url": "https://placehold.co/150x150/f7fafc/1a202c?text=Rheina"},
        {"name": "Afni Ayu", "role": "Actuarial Science", "img_url": "http://googleusercontent.com/image_generation_content/0"},
        {"name": "Delta", "role": "Actuarial Science", "img_url": "https://placehold.co/150x150/f0f9e8/4b5563?text=Delta"},
    ]

    st.markdown('<h2 class="text-4xl font-extrabold text-gray-900 mb-4 tracking-tight">WHO WE ARE</h2>', unsafe_allow_html=True)
    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
    st.markdown('<p class="text-gray-600 mb-4 leading-relaxed">ok.</p>', unsafe_allow_html=True)
    st.markdown('<p class="text-gray-600 font-semibold italic">Ho.</p>', unsafe_allow_html=True)
    
    st.markdown("<div class='mt-16'></div>", unsafe_allow_html=True)

    st.markdown('<h2 class="text-4xl font-extrabold text-gray-900 mb-12 tracking-tight text-center">MEET OUR TEAM</h2>', unsafe_allow_html=True)
    
    col_r, col_a, col_d = st.columns([1, 1, 1])

    def render_team_card(col, data):
        col.markdown(f"""
        <div class="team-card">
            <div class="team-circle-container">
                <img src="{data['img_url']}" alt="{data['name']} Profile" class="team-circle-img" onerror="this.onerror=null; this.src='https://placehold.co/150x150/f7fafc/1a202c?text=Foto'">
            </div>
            <h3 class="mt-6 text-xl font-bold text-gray-900">{data['name']}</h3>
            <p class="text-sm text-gray-500">{data['role']}</p>
        </div>
        """, unsafe_allow_html=True)

    render_team_card(col_r, team_data[0])
    render_team_card(col_a, team_data[1])
    render_team_card(col_d, team_data[2])
    
    st.markdown("<div class='mt-16 border-t border-gray-200'></div>", unsafe_allow_html=True)

# --- FUNGSI UTAMA DAN NAVIGASI ---

def main():
    apply_custom_css()

    st.markdown("""
        <div class='header-bg' style='padding: 1rem 1.5rem; margin: -1rem -1rem 1rem -1rem; border-radius: 0.5rem;'>
            <h3 style='margin: 0; font-size: 1.25rem; font-weight: 700;'>APLIKASI PENDIDIKAN</h3>
        </div>
    """, unsafe_allow_html=True)

    st.sidebar.title("Navigasi Aplikasi")
    
    page_selection = st.sidebar.radio(
        "Pilih Halaman:",
        (PAGE_ABOUT, PAGE_GRAPH)
    )

    if page_selection == PAGE_ABOUT:
        about_page()
    elif page_selection == PAGE_GRAPH:
        graph_page()


if __name__ == "__main__":
    main()
