import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Home | Poker Tracker",
    page_icon="🏠",
    layout="wide"
)

# Custom CSS for sleek, modern styling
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
    
    /* Modern header styling */
    .page-header {
        text-align: center;
        color: #ffffff;
        font-size: 2.8em;
        font-weight: 700;
        margin-bottom: 0.3em;
        letter-spacing: -0.02em;
    }
    
    /* Red section headers */
    .section-header {
        background: #7f1d1d;
        color: #ffffff;
        padding: 1.2em 1.5em;
        border-radius: 16px;
        margin: 2em 0 1.2em 0;
        border: 2px solid #991b1b;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(127, 29, 29, 0.3);
    }
    
    /* Modern card design - red */
    .modern-card {
        background: #7f1d1d;
        border-radius: 20px;
        padding: 1.5em;
        box-shadow: 0 4px 12px rgba(127, 29, 29, 0.2);
        border: 2px solid #991b1b;
        transition: all 0.3s ease;
    }
    
    .modern-card:hover {
        box-shadow: 0 8px 20px rgba(127, 29, 29, 0.4);
        transform: translateY(-2px);
    }
    
    /* Sleek metrics */
    div[data-testid="stMetricValue"] {
        font-size: 2.2em;
        font-weight: 600;
        color: #ffffff;
        letter-spacing: -0.02em;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 0.85em;
        font-weight: 500;
        color: #fca5a5;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Modern buttons */
    .stButton button {
        border-radius: 12px;
        font-weight: 500;
        border: none;
        transition: all 0.2s ease;
        letter-spacing: 0.01em;
    }
    
    .stButton button[kind="primary"] {
        background: #7f1d1d;
        border: 2px solid #991b1b;
        color: white;
    }
    
    .stButton button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(127, 29, 29, 0.4);
    }
    
    /* Sleek forms */
    .stTextInput input, .stNumberInput input, .stSelectbox select {
        border-radius: 10px;
        border: 1.5px solid #4ade80;
        padding: 0.6em 0.8em;
        font-size: 0.95em;
        background-color: #134d33;
        color: #ffffff;
    }
    
    .stTextInput input:focus, .stNumberInput input:focus, .stSelectbox select:focus {
        border-color: #4ade80;
        box-shadow: 0 0 0 3px rgba(74, 222, 128, 0.2);
    }
    
    /* Text colors */
    label, .stMarkdown, p {
        color: #d1d5db !important;
    }
    
    /* Modern dataframe */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 2px solid #991b1b;
        background-color: #134d33;
    }
    
    /* Clean dividers */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, #4ade80, transparent);
        margin: 2em 0;
    }
</style>
""", unsafe_allow_html=True)

# Navigation buttons
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    nav_col1, nav_col2 = st.columns(2)
    with nav_col1:
        if st.button("🏠 Home", use_container_width=True, type="primary"):
            st.rerun()
    with nav_col2:
        if st.button("🏆 Leaderboard", use_container_width=True):
            st.switch_page("pages/2_Leaderboard.py")

# Page header with modern design
st.markdown('<h1 class="page-header">Live Game Tracker</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #d1d5db; font-size: 1em; font-weight: 400; margin-bottom: 1em; letter-spacing: 0.02em;">Track balances and manage chip transfers</p>', unsafe_allow_html=True)

st.markdown("---")

# Initialize session state for players if not exists
if 'players' not in st.session_state:
    st.session_state.players = []

# Display game stats at the top
if st.session_state.players:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Players", len(st.session_state.players))
    
    with col2:
        total_debt = sum(player['Balance'] for player in st.session_state.players)
        st.metric("Total Balance", f"₹{total_debt}")
    
    with col3:
        avg_balance = total_debt / len(st.session_state.players)
        st.metric("Average Balance", f"₹{avg_balance:.0f}")
    
    with col4:
        max_debt = min(player['Balance'] for player in st.session_state.players)
        st.metric("Highest Debt", f"₹{max_debt}")

st.markdown("---")

# ==================== ADD NEW PLAYER ====================
st.markdown('<div class="section-header"><h3 style="margin: 0; font-weight: 600;">Add Player</h3></div>', unsafe_allow_html=True)

with st.form("add_player_form", clear_on_submit=True):
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        player_name = st.text_input(
            "Player Name", 
            placeholder="Enter name",
            help="Name of the player joining the game"
        )
    
    with col2:
        initial_amount = st.number_input(
            "Buy-in Amount (₹)", 
            min_value=0, 
            value=100, 
            step=50,
            help="Initial chips taken"
        )
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        submit_player = st.form_submit_button("Add Player", use_container_width=True, type="primary")
    
    if submit_player:
        if not player_name:
            st.error("⚠️ Please enter a player name!")
        elif player_name in [player['Name'] for player in st.session_state.players]:
            st.error(f"⚠️ Player '{player_name}' is already in the current game!")
        elif initial_amount <= 0:
            st.error("⚠️ Initial amount must be greater than 0!")
        else:
            # Add player with NEGATIVE balance (debt to bank)
            new_player = {
                'Name': player_name,
                'Balance': -initial_amount
            }
            st.session_state.players.append(new_player)
            st.success(f"Added **{player_name}** with balance **₹{-initial_amount}**")
            st.balloons()
            st.rerun()

# ==================== CURRENT GAME ====================
st.markdown('<div class="section-header"><h3 style="margin: 0; font-weight: 600;">Current Game</h3></div>', unsafe_allow_html=True)

if st.session_state.players:
    # Display current players and balances
    df = pd.DataFrame(st.session_state.players)
    
    # Add styling to the dataframe
    def color_balance(val):
        """Color code the balance values"""
        val_num = float(val.replace('₹', ''))
        color = '#ef4444' if val_num < 0 else '#22c55e'
        return f'color: {color}; font-weight: bold;'
    
    display_df = df.copy()
    display_df['Balance'] = display_df['Balance'].apply(lambda x: f"₹{x}")
    
    st.dataframe(
        display_df, 
        use_container_width=True, 
        hide_index=True,
        column_config={
            "Name": st.column_config.TextColumn("Player", width="large"),
            "Balance": st.column_config.TextColumn("Balance", width="medium")
        }
    )
    
    # Reset game button
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("Reset Game", type="secondary", use_container_width=True):
            st.session_state.players = []
            st.success("Game reset successfully!")
            st.rerun()
else:
    st.info("No players in the game. Add players above to begin.")

# ==================== TRANSFER CHIPS ====================
if len(st.session_state.players) >= 2:
    st.markdown('<div class="section-header"><h3 style="margin: 0; font-weight: 600;">Transfer Chips</h3></div>', unsafe_allow_html=True)
    
    with st.form("transfer_form"):
        col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
        
        player_names = [player['Name'] for player in st.session_state.players]
        
        with col1:
            from_player = st.selectbox(
                "From Player",
                player_names,
                help="Player giving chips"
            )
        
        with col2:
            to_player = st.selectbox(
                "To Player",
                player_names,
                help="Player receiving chips"
            )
        
        with col3:
            transfer_amount = st.number_input(
                "Amount (₹)",
                min_value=0,
                value=50,
                step=10,
                help="Transfer amount"
            )
        
        with col4:
            st.markdown("<br>", unsafe_allow_html=True)
            submit_transfer = st.form_submit_button("Transfer", use_container_width=True, type="primary")
        
        if submit_transfer:
            if from_player == to_player:
                st.error("Cannot transfer to the same player")
            elif transfer_amount <= 0:
                st.error("Transfer amount must be greater than 0")
            else:
                # Update balances based on debt-to-bank logic
                for player in st.session_state.players:
                    if player['Name'] == from_player:
                        # Giving player returns money to bank (balance increases)
                        old_balance = player['Balance']
                        player['Balance'] += transfer_amount
                        from_change = f"₹{old_balance} → ₹{player['Balance']}"
                    elif player['Name'] == to_player:
                        # Receiving player takes money from bank (balance decreases)
                        old_balance = player['Balance']
                        player['Balance'] -= transfer_amount
                        to_change = f"₹{old_balance} → ₹{player['Balance']}"
                
                st.success(f"Transferred ₹{transfer_amount}")
                st.rerun()

# ==================== END GAME & SAVE RESULTS ====================
if st.session_state.players:
    st.markdown('<div class="section-header"><h3 style="margin: 0; font-weight: 600;">End Game</h3></div>', unsafe_allow_html=True)
    
    with st.form("end_game_form"):
        st.markdown("##### Final chip counts")
        
        final_chips = {}
        
        # Create input for each player in columns
        cols = st.columns(min(3, len(st.session_state.players)))
        for idx, player in enumerate(st.session_state.players):
            with cols[idx % 3]:
                final_chips[player['Name']] = st.number_input(
                    f"{player['Name']}",
                    min_value=0,
                    value=0,
                    step=10,
                    key=f"final_{player['Name']}",
                    help=f"Current balance: ₹{player['Balance']}"
                )
        
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            confirm_save = st.form_submit_button("Save Results", type="primary", use_container_width=True)
        
        if confirm_save:
            # Calculate net earnings
            results = []
            
            for player in st.session_state.players:
                player_name = player['Name']
                current_balance = player['Balance']
                chips_in_hand = final_chips[player_name]
                
                # Net Earning = Final Chips + Current Balance
                net_earning = chips_in_hand + current_balance
                
                results.append({
                    'Name': player_name,
                    'Net Earning': net_earning
                })
            
            # Save to CSV
            csv_file = 'leaderboard.csv'
            
            if os.path.exists(csv_file):
                # Append to existing file
                existing_df = pd.read_csv(csv_file)
                new_df = pd.DataFrame(results)
                combined_df = pd.concat([existing_df, new_df], ignore_index=True)
                combined_df.to_csv(csv_file, index=False)
            else:
                # Create new file
                new_df = pd.DataFrame(results)
                new_df.to_csv(csv_file, index=False)
            
            # Show results before clearing
            st.balloons()
            st.success("Game results saved successfully!")
            
            st.markdown("##### Final Results")
            results_df = pd.DataFrame(results)
            
            # Add winner/loser indicators
            display_results = results_df.copy()
            display_results['Status'] = display_results['Net Earning'].apply(
                lambda x: "Win" if x > 0 else ("Loss" if x < 0 else "Even")
            )
            display_results['Net Earning'] = display_results['Net Earning'].apply(lambda x: f"₹{x}")
            
            st.dataframe(
                display_results, 
                use_container_width=True, 
                hide_index=True,
                column_config={
                    "Name": st.column_config.TextColumn("Player", width="medium"),
                    "Net Earning": st.column_config.TextColumn("Net Earning", width="medium"),
                    "Status": st.column_config.TextColumn("Status", width="medium")
                }
            )
            
            # Clear session state
            st.session_state.players = []
            
            st.info("👆 Game has been reset. You can start a new game now!")
