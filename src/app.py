import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import mysql.connector

# Must be the very first Streamlit command
st.set_page_config(page_title="Premium Sales Dashboard", layout="wide", page_icon="📈")

# Premium Custom CSS for Rich Aesthetics
st.markdown("""
<style>
    /* Main Background & Text */
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }
    
    /* Elegant Headers */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #fbbf24;
        font-weight: 600;
    }

    /* Metric Cards Styling (Glassmorphism) */
    div[data-testid="metric-container"] {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(251, 191, 36, 0.15);
        border: 1px solid rgba(251, 191, 36, 0.3);
    }
    
    div[data-testid="stMetricValue"] > div {
        color: #34d399;
        font-size: 2.5rem !important;
        font-weight: 800;
    }

    div[data-testid="stMetricLabel"] > div {
        color: #94a3b8;
        font-size: 1.1rem !important;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
</style>
""", unsafe_allow_html=True)

st.title("📈 Advanced Sales Analytics")
st.markdown("<p style='color: #cbd5e1; font-size: 1.2rem; margin-top: -10px;'>Interactive real-time dashboard built with SQL, Pandas, and Altair.</p>", unsafe_allow_html=True)
st.divider()

@st.cache_resource
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Praveen@2004',
        database='sales_analysis'
    )

try:
    conn = get_db_connection()
    
    # ---------------------------
    # KPI METRICS ROW
    # ---------------------------
    st.markdown("### 📊 Key Performance Indicators")
    kpi1, kpi2, kpi3 = st.columns(3)
    
    # KPI 1: Total Revenue
    rev_query = """
    SELECT SUM(p.price * s.quantity) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id;
    """
    revenue_df = pd.read_sql(rev_query, conn)
    total_revenue = revenue_df['total_revenue'].iloc[0] or 0
    kpi1.metric("Total Revenue", f"${total_revenue:,.2f}")
    
    # KPI 2: Total Items Sold
    items_query = "SELECT SUM(quantity) AS total_items FROM sales;"
    items_df = pd.read_sql(items_query, conn)
    total_items = items_df['total_items'].iloc[0] or 0
    kpi2.metric("Total Units Sold", f"{total_items:,}")
    
    # KPI 3: Best Region
    region_query = """
    SELECT s.region, SUM(p.price * s.quantity) AS revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY s.region
    ORDER BY revenue DESC LIMIT 1;
    """
    best_region_df = pd.read_sql(region_query, conn)
    best_region = best_region_df['region'].iloc[0] if not best_region_df.empty else "N/A"
    best_region_rev = best_region_df['revenue'].iloc[0] if not best_region_df.empty else 0
    kpi3.metric("Top Region", f"{best_region}", f"${best_region_rev:,.0f}")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ---------------------------
    # VISUALIZATIONS ROW 1
    # ---------------------------
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📦 Top Selling Products")
        prod_query = """
        SELECT p.product_name, SUM(s.quantity) AS total_quantity
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_name
        ORDER BY total_quantity DESC;
        """
        top_prod_df = pd.read_sql(prod_query, conn)
        
        # Premium Bar Chart using Altair
        bar_chart = alt.Chart(top_prod_df).mark_bar(
            cornerRadiusTopLeft=8, 
            cornerRadiusTopRight=8,
            color=alt.Gradient(
                gradient='linear',
                stops=[alt.GradientStop(color='#60a5fa', offset=0), 
                       alt.GradientStop(color='#a78bfa', offset=1)],
                x1=1, x2=1, y1=1, y2=0
            )
        ).encode(
            x=alt.X('product_name:N', sort='-y', title='Product Name', axis=alt.Axis(labelAngle=0, labelColor='#e2e8f0', titleColor='#94a3b8', labelFontSize=12)),
            y=alt.Y('total_quantity:Q', title='Units Sold', axis=alt.Axis(labelColor='#e2e8f0', titleColor='#94a3b8')),
            tooltip=[alt.Tooltip('product_name:N', title='Product'), alt.Tooltip('total_quantity:Q', title='Units Sold')]
        ).properties(height=380).configure_view(strokeWidth=0).configure_axis(gridColor='rgba(255,255,255,0.05)')
        
        st.altair_chart(bar_chart, use_container_width=True)

    with col2:
        st.markdown("### 🌍 Revenue by Region (Donut Chart)")
        reg_query = """
        SELECT s.region, SUM(p.price * s.quantity) AS revenue
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY s.region;
        """
        region_df = pd.read_sql(reg_query, conn)
        
        # Premium Donut Chart using Altair
        donut_chart = alt.Chart(region_df).mark_arc(
            innerRadius=70, 
            outerRadius=140,
            stroke="#0f172a", 
            strokeWidth=3,
            cornerRadius=5
        ).encode(
            theta=alt.Theta(field="revenue", type="quantitative"),
            color=alt.Color(field="region", type="nominal", 
                            scale=alt.Scale(range=['#38bdf8', '#fbbf24', '#f87171', '#34d399']), 
                            legend=alt.Legend(title="Region", labelColor='#e2e8f0', titleColor='#94a3b8', labelFontSize=12)),
            tooltip=[alt.Tooltip('region:N', title='Region'), alt.Tooltip('revenue:Q', title='Revenue', format='$,.2f')]
        ).properties(height=380).configure_view(strokeWidth=0)
        
        st.altair_chart(donut_chart, use_container_width=True)

    st.divider()
    
    # ---------------------------
    # VISUALIZATIONS ROW 2
    # ---------------------------
    st.markdown("### 📈 Monthly Revenue & Sales Trend")
    
    month_query = """
    SELECT 
        MONTHNAME(sale_date) AS month, 
        MONTH(sale_date) AS month_num,
        SUM(p.price * s.quantity) AS total_revenue,
        SUM(quantity) AS total_units
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY month, month_num
    ORDER BY month_num;
    """
    monthly_df = pd.read_sql(month_query, conn)
    
    # Ensure there's a categorical order to the months
    months_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    
    # Smooth Area Chart using Altair
    area_chart = alt.Chart(monthly_df).mark_area(
        line={'color': '#fbbf24', 'strokeWidth': 4},
        color=alt.Gradient(
            gradient='linear',
            stops=[alt.GradientStop(color='#fbbf24', offset=0), 
                   alt.GradientStop(color='rgba(251, 191, 36, 0.05)', offset=1)],
            x1=1, x2=1, y1=0, y2=1
        ),
        opacity=0.8,
        interpolate='monotone' # This makes the line smooth
    ).encode(
        x=alt.X('month:N', sort=months_order, title='', axis=alt.Axis(labelColor='#e2e8f0', titleColor='#94a3b8', labelFontSize=13, labelPadding=10)),
        y=alt.Y('total_revenue:Q', title='Total Revenue ($)', axis=alt.Axis(labelColor='#e2e8f0', titleColor='#94a3b8', format='$,.0f')),
        tooltip=[
            alt.Tooltip('month:N', title='Month'), 
            alt.Tooltip('total_revenue:Q', title='Revenue', format='$,.2f'),
            alt.Tooltip('total_units:Q', title='Units Sold')
        ]
    ).mark_area(
        point=alt.OverlayMarkDef(color="#fbbf24", size=100, filled=True, opacity=1)
    ).properties(height=450).configure_view(strokeWidth=0).configure_axis(gridColor='rgba(255,255,255,0.05)')
    
    # Rebuilding the area chart cleanly to ensure points show up properly
    base = alt.Chart(monthly_df).encode(
        x=alt.X('month:N', sort=months_order, title='', axis=alt.Axis(labelColor='#e2e8f0', titleColor='#94a3b8', labelFontSize=13, labelPadding=10, grid=False)),
        y=alt.Y('total_revenue:Q', title='Total Revenue ($)', axis=alt.Axis(labelColor='#e2e8f0', titleColor='#94a3b8', format='$,.0f', gridColor='rgba(255,255,255,0.05)')),
        tooltip=[
            alt.Tooltip('month:N', title='Month'), 
            alt.Tooltip('total_revenue:Q', title='Revenue', format='$,.2f'),
            alt.Tooltip('total_units:Q', title='Units Sold')
        ]
    )
    
    area = base.mark_area(
        line={'color': '#fbbf24', 'strokeWidth': 4},
        color=alt.Gradient(
            gradient='linear',
            stops=[alt.GradientStop(color='#fbbf24', offset=0), 
                   alt.GradientStop(color='rgba(251, 191, 36, 0.01)', offset=1)],
            x1=1, x2=1, y1=0, y2=1
        ),
        interpolate='monotone'
    )
    
    points = base.mark_circle(size=120, color="#ffffff", opacity=1, stroke="#fbbf24", strokeWidth=3)
    
    final_chart = (area + points).properties(height=450).configure_view(strokeWidth=0)
    st.altair_chart(final_chart, use_container_width=True)

        
except Exception as e:
    st.error(f"❌ Database Connection Failed: {e}")
