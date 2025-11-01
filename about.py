import streamlit as st
import base64

def about_page():
    # Menggunakan fungsionalitas st.markdown dan st.container untuk mereplikasi layout Tailwind
    
    # Inisialisasi styling global (sebagian besar akan ditangani oleh Streamlit, 
    # tetapi kita bisa menambahkan CSS kustom untuk beberapa elemen)
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        
        /* Font dan Background Global */
        html, body, [data-testid="stAppViewBlockContainer"] {
            font-family: 'Inter', sans-serif;
            background-color: #f8f8f8;
        }

        /* Styling Header dan Navigasi */
        .header-bg {
            background-color: #0d3463;
            color: white;
            padding: 4px 0;
        }
        
        /* Card Tim */
        .team-card {
            display: flex;
            flex-direction: column;
            align-items: center;
            width: 250px;
            padding: 24px;
            background-color: white;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
            transition: box-shadow 0.3s, transform 0.3s;
            margin: 10px;
        }
        .team-card:hover {
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
            transform: translateY(-5px);
        }
        .team-circle {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            border: 4px solid #ffffff;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
            object-fit: cover;
        }
        .team-grid {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 20px;
            margin-top: 30px;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # --- Konten Halaman Biodata ---
    
    st.markdown('<div class="header-bg"></div>', unsafe_allow_html=True) # Mereplikasi Top Info Bar

    # Header WHO WE ARE
    st.markdown(
        """
        <div style="text-align: center; margin-top: 50px;">
            <h2 style="font-size: 3rem; font-weight: 800; color: #1f2937; margin-bottom: 30px; letter-spacing: -0.025em;">WHO WE ARE</h2>
            <p style="color: #4b5563; margin-bottom: 1rem; line-height: 1.6;">ok.</p>
            <p style="color: #4b5563; font-weight: 600; font-style: italic;">Ho.</p>
        </div>
        """, unsafe_allow_html=True
    )

    # Header MEET OUR TEAM
    st.markdown(
        """
        <div style="text-align: center; margin-top: 50px; margin-bottom: 30px;">
            <h2 style="font-size: 3rem; font-weight: 800; color: #1f2937; letter-spacing: -0.025em;">MEET OUR TEAM</h2>
        </div>
        """, unsafe_allow_html=True
    )

    # Data Anggota Tim
    team_members = [
        {"name": "Rheina Ethelion", "title": "Actuarial Science", "image_url": "https://placehold.co/150x150/f0f9e8/4b5563?text=Rheina"},
        {"name": "Afni Ayu", "title": "Actuarial Science", "image_url": "https://placehold.co/150x150/d1d5db/4b5563?text=Afni"},
        {"name": "Delta", "title": "Actuarial Science", "image_url": "https://placehold.co/150x150/9ca3af/4b5563?text=Delta"},
    ]
    
    # Membuat grid tim menggunakan HTML/CSS kustom
    team_html = '<div class="team-grid">'
    
    for member in team_members:
        # Menggunakan placeholder image_url karena file lokal 'mystahs.jpg' tidak dapat diakses di Streamlit Cloud
        team_html += f"""
        <div class="team-card">
            <img src="{member['image_url']}" alt="{member['name']}" class="team-circle">
            <h3 style="margin-top: 1.5rem; font-size: 1.25rem; font-weight: 700; color: #1f2937;">{member['name']}</h3>
            <p style="font-size: 0.875rem; color: #6b7280;">{member['title']}</p>
        </div>
        """
    
    team_html += '</div>'
    
    st.markdown(team_html, unsafe_allow_html=True)

    # Footer
    st.markdown(
        """
        <footer style="margin-top: 4rem; border-top: 1px solid #e5e7eb; padding: 2rem 0;">
        </footer>
        """, unsafe_allow_html=True
    )
