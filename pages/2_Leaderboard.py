import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Leaderboard | Poker Tracker",
    page_icon="🏆",
    layout="wide"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Dark green background */
    .stApp {
        background-color: #1a4d2e;
    }
    
    /* Header styling */
    .page-header {
        text-align: center;
        color: #ffffff;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 0.5em;
    }
    
    /* Trophy styling */
    .trophy-icon {
        text-align: center;
        font-size: 5em;
        margin: 0.5em 0;
    }
    
    /* Red section headers */
    .section-header {
        background: #7f1d1d;
        color: white;
        padding: 1em;
        border-radius: 16px;
        margin: 1.5em 0 1em 0;
        border: 2px solid #991b1b;
        box-shadow: 0 4px 12px rgba(127, 29, 29, 0.3);
    }
    
    /* Podium styling - red boxes */
    .podium {
        text-align: center;
        padding: 2em;
        border-radius: 15px;
        background: #7f1d1d;
        border: 2px solid #991b1b;
        color: white;
        box-shadow: 0 6px 16px rgba(127, 29, 29, 0.4);
        margin: 1em 0;
    }
    
    .gold {
        border: 3px solid #fbbf24;
    }
    
    .silver {
        border: 3px solid #94a3b8;
    }
    
    .bronze {
        border: 3px solid #cd7f32;
    }
    
    /* Text colors */
    label, .stMarkdown, p {
        color: #d1d5db !important;
    }
    
    /* Metrics */
    div[data-testid="stMetricValue"] {
        color: #ffffff;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #fca5a5;
    }
    
    /* Buttons */
    .stButton button[kind="primary"] {
        background: #7f1d1d;
        border: 2px solid #991b1b;
        color: white;
    }
    
    /* Dataframe */
    .stDataFrame {
        background-color: #134d33;
        border: 2px solid #991b1b;
        border-radius: 16px;
    }
</style>
""", unsafe_allow_html=True)

# Navigation buttons
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    nav_col1, nav_col2 = st.columns(2)
    with nav_col1:
        if st.button("🏠 Home", use_container_width=True):
            st.switch_page("pages/1_Home.py")
    with nav_col2:
        if st.button("🏆 Leaderboard", use_container_width=True, type="primary"):
            st.rerun()

# Page header
st.markdown('<div class="trophy-icon">🏆</div>', unsafe_allow_html=True)
st.markdown('<h1 class="page-header">LEADERBOARD</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #64748b; font-size: 1.1em; margin-bottom: 2em;">All-Time Player Statistics & Rankings</p>', unsafe_allow_html=True)

st.markdown("---")

# CSV file path
csv_file = 'leaderboard.csv'

# Check if leaderboard file exists
if not os.path.exists(csv_file):
    st.markdown("""
    <div style='background: #f1f5f9; 
                padding: 3em; border-radius: 20px; text-align: center; color: #475569;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
        <div style='font-size: 5em; margin-bottom: 0.3em;'>🎲</div>
        <h2 style='margin: 0.5em 0; color: #334155;'>No Games Played Yet</h2>
        <p style='font-size: 1.2em;'>Start a game on the Home page to see statistics here!</p>
    </div>
    """, unsafe_allow_html=True)
else:
    # Read the leaderboard data
    df = pd.read_csv(csv_file)
    
    if df.empty:
        st.markdown("""
        <div style='background: #f1f5f9; 
                    padding: 3em; border-radius: 20px; text-align: center; color: #475569;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
            <div style='font-size: 5em; margin-bottom: 0.3em;'>🎲</div>
            <h2 style='margin: 0.5em 0; color: #334155;'>No Games Played Yet</h2>
            <p style='font-size: 1.2em;'>Start a game on the Home page to see statistics here!</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        # ==================== STATISTICS OVERVIEW ====================
        col1, col2, col3, col4 = st.columns(4)
        
        total_games = len(df)
        unique_players = df['Name'].nunique()
        total_earnings = df['Net Earning'].sum()
        avg_earning_per_game = total_earnings / total_games if total_games > 0 else 0
        
        with col1:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #94a3b8 0%, #64748b 100%); 
                        padding: 1.5em; border-radius: 15px; text-align: center; color: white;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <div style='font-size: 2.5em;'>👥</div>
                <h3 style='margin: 0.5em 0;'>{}</h3>
                <p style='margin: 0;'>Total Players</p>
            </div>
            """.format(unique_players), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #64748b 0%, #475569 100%); 
                        padding: 1.5em; border-radius: 15px; text-align: center; color: white;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <div style='font-size: 2.5em;'>🎮</div>
                <h3 style='margin: 0.5em 0;'>{}</h3>
                <p style='margin: 0;'>Games Played</p>
            </div>
            """.format(total_games), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #52796f 0%, #354f52 100%); 
                        padding: 1.5em; border-radius: 15px; text-align: center; color: white;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <div style='font-size: 2.5em;'>💰</div>
                <h3 style='margin: 0.5em 0;'>₹{:.0f}</h3>
                <p style='margin: 0;'>Total Circulation</p>
            </div>
            """.format(abs(total_earnings)), unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #84a98c 0%, #52796f 100%); 
                        padding: 1.5em; border-radius: 15px; text-align: center; color: white;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                <div style='font-size: 2.5em;'>📊</div>
                <h3 style='margin: 0.5em 0;'>₹{:.0f}</h3>
                <p style='margin: 0;'>Avg per Game</p>
            </div>
            """.format(abs(avg_earning_per_game)), unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ==================== ALL-TIME NET EARNINGS ====================
        st.markdown('<div class="section-header"><h2 style="margin: 0;">🏆 All-Time Rankings</h2></div>', unsafe_allow_html=True)
        
        # Group by player name and sum net earnings
        leaderboard = df.groupby('Name')['Net Earning'].sum().reset_index()
        
        # Sort by net earning (descending)
        leaderboard = leaderboard.sort_values('Net Earning', ascending=False).reset_index(drop=True)
        
        # Add rank column
        leaderboard.insert(0, 'Rank', range(1, len(leaderboard) + 1))
        
        # Display top 3 as podium
        if len(leaderboard) >= 3:
            st.markdown("<h3 style='text-align: center; color: #334155; margin: 2em 0 1em 0;'>🥇 Top 3 Players 🥇</h3>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            # Gold medal - 1st place
            with col2:
                first = leaderboard.iloc[0]
                st.markdown("""
                <div class='podium gold'>
                    <div style='font-size: 4em;'>🥇</div>
                    <h2 style='margin: 0.3em 0; color: #fbbf24;'>{}</h2>
                    <p style='font-size: 1.8em; font-weight: bold; margin: 0; color: #fde047;'>₹{}</p>
                    <p style='margin-top: 0.5em; color: #fef3c7;'>Champion</p>
                </div>
                """.format(first['Name'], first['Net Earning']), unsafe_allow_html=True)
            
            # Silver medal - 2nd place
            with col1:
                second = leaderboard.iloc[1]
                st.markdown("<br><br>", unsafe_allow_html=True)
                st.markdown("""
                <div class='podium silver'>
                    <div style='font-size: 3em;'>🥈</div>
                    <h3 style='margin: 0.3em 0; color: #e5e7eb;'>{}</h3>
                    <p style='font-size: 1.5em; font-weight: bold; margin: 0; color: #f3f4f6;'>₹{}</p>
                    <p style='margin-top: 0.5em; color: #f9fafb;'>Runner-up</p>
                </div>
                """.format(second['Name'], second['Net Earning']), unsafe_allow_html=True)
            
            # Bronze medal - 3rd place
            with col3:
                third = leaderboard.iloc[2]
                st.markdown("<br><br>", unsafe_allow_html=True)
                st.markdown("""
                <div class='podium bronze'>
                    <div style='font-size: 3em;'>🥉</div>
                    <h3 style='margin: 0.3em 0; color: #fb923c;'>{}</h3>
                    <p style='font-size: 1.5em; font-weight: bold; margin: 0; color: #fdba74;'>₹{}</p>
                    <p style='margin-top: 0.5em; color: #fed7aa;'>Third Place</p>
                </div>
                """.format(third['Name'], third['Net Earning']), unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
        
        # Full leaderboard table
        st.subheader("📊 Complete Rankings")
        
        # Add medal emojis for top 3
        def get_rank_emoji(rank):
            if rank == 1:
                return "🥇"
            elif rank == 2:
                return "🥈"
            elif rank == 3:
                return "🥉"
            else:
                return f"#{rank}"
        
        display_leaderboard = leaderboard.copy()
        display_leaderboard['Rank'] = display_leaderboard['Rank'].apply(get_rank_emoji)
        display_leaderboard['Net Earning'] = display_leaderboard['Net Earning'].apply(lambda x: f"₹{x}")
        
        # Add performance indicator
        display_leaderboard['Performance'] = leaderboard['Net Earning'].apply(
            lambda x: "🔥 Hot" if x > 0 else ("❄️ Cold" if x < 0 else "⚖️ Neutral")
        )
        
        st.dataframe(
            display_leaderboard,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Rank": st.column_config.TextColumn("🏅 Rank", width="small"),
                "Name": st.column_config.TextColumn("👤 Player", width="medium"),
                "Net Earning": st.column_config.TextColumn("💵 Total Earnings", width="medium"),
                "Performance": st.column_config.TextColumn("📈 Performance", width="medium")
            }
        )
        
        # ==================== VISUALIZATIONS ====================
        st.markdown('<div class="section-header"><h2 style="margin: 0;">📈 Performance Analytics</h2></div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Bar chart for earnings
            fig_bar = px.bar(
                leaderboard,
                x='Name',
                y='Net Earning',
                title='💰 Net Earnings by Player',
                color='Net Earning',
                color_continuous_scale=['#ef4444', '#fbbf24', '#22c55e'],
                labels={'Net Earning': 'Total Earnings (₹)', 'Name': 'Player'}
            )
            fig_bar.update_layout(
                showlegend=False,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(size=12)
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with col2:
            # Pie chart for win/loss distribution
            win_loss = leaderboard.copy()
            win_loss['Category'] = win_loss['Net Earning'].apply(
                lambda x: 'Winners' if x > 0 else ('Losers' if x < 0 else 'Break-even')
            )
            category_counts = win_loss['Category'].value_counts()
            
            fig_pie = px.pie(
                values=category_counts.values,
                names=category_counts.index,
                title='🎯 Winners vs Losers Distribution',
                color_discrete_sequence=['#22c55e', '#ef4444', '#64748b']
            )
            fig_pie.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(size=12)
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        # ==================== GAME HISTORY ====================
        st.markdown('<div class="section-header"><h2 style="margin: 0;">📜 Full Game History</h2></div>', unsafe_allow_html=True)
        
        # Add game numbers
        history_df = df.copy()
        history_df = history_df.iloc[::-1].reset_index(drop=True)
        history_df.insert(0, 'Game #', range(len(history_df), 0, -1))
        
        # Format earnings
        display_history = history_df.copy()
        display_history['Net Earning'] = display_history['Net Earning'].apply(lambda x: f"₹{x}")
        
        # Add result emoji
        display_history['Result'] = history_df['Net Earning'].apply(
            lambda x: "✅ Win" if x > 0 else ("❌ Loss" if x < 0 else "➖ Even")
        )
        
        st.dataframe(
            display_history,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Game #": st.column_config.NumberColumn("🎮 Game", width="small"),
                "Name": st.column_config.TextColumn("👤 Player", width="medium"),
                "Net Earning": st.column_config.TextColumn("💵 Net Earning", width="medium"),
                "Result": st.column_config.TextColumn("📊 Result", width="small")
            }
        )
        
        # ==================== DOWNLOAD OPTIONS ====================
        st.markdown('<div class="section-header"><h2 style="margin: 0;">⬇️ Export Data</h2></div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            csv_leaderboard = leaderboard.to_csv(index=False)
            st.download_button(
                label="📥 Download Leaderboard",
                data=csv_leaderboard,
                file_name="poker_leaderboard.csv",
                mime="text/csv",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            csv_history = df.to_csv(index=False)
            st.download_button(
                label="📥 Download Full History",
                data=csv_history,
                file_name="poker_game_history.csv",
                mime="text/csv",
                use_container_width=True,
                type="primary"
            )
        
        with col3:
            # Summary stats download
            summary_stats = pd.DataFrame({
                'Metric': ['Total Players', 'Total Games', 'Total Circulation', 'Average per Game'],
                'Value': [unique_players, total_games, abs(total_earnings), abs(avg_earning_per_game)]
            })
            csv_stats = summary_stats.to_csv(index=False)
            st.download_button(
                label="📥 Download Statistics",
                data=csv_stats,
                file_name="poker_statistics.csv",
                mime="text/csv",
                use_container_width=True,
                type="primary"
            )
        
        # Reset Leaderboard Section
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("---")
        st.markdown("<h3 style='text-align: center; color: #ffffff; margin: 2em 0 1em 0;'>⚠️ Danger Zone</h3>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🗑️ Reset Leaderboard", use_container_width=True, type="secondary"):
                # Delete the CSV file
                if os.path.exists(csv_file):
                    os.remove(csv_file)
                    st.success("✅ Leaderboard has been reset successfully!")
                    st.balloons()
                    st.rerun()
                else:
                    st.info("No leaderboard data to reset.")

# Sidebar removed - using top navigation instead
