# ♠️ Poker Chip Tracker

A multipage Streamlit application designed to track poker chip balances and player earnings over multiple games using a debt-to-the-bank accounting system.

## 🎯 Features

- **Debt-to-the-Bank Logic**: Unique accounting system where buy-ins are recorded as negative balances
- **Live Game Tracking**: Add players, track balances, and transfer chips in real-time
- **All-Time Leaderboard**: View cumulative earnings across all games
- **Game History**: Complete record of all played games
- **Currency**: All amounts in Indian Rupees (₹)

## 💡 Understanding the System

When a player buys in for ₹30, they are taking ₹30 *from* the bank, so their balance starts at **-₹30**.

**Transfer Logic:**
- Player A gives ₹30 to Player B
- Player A returns ₹30 to bank → balance increases by ₹30 (e.g., -₹100 → -₹70)
- Player B receives ₹30 from bank → balance decreases by ₹30 (e.g., -₹50 → -₹80)

**Net Earning Calculation:**
```
Net Earning = Final Chips in Hand + Current Balance
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

1. Clone this repository or download the files

2. Install required packages:
```bash
pip install -r requirements.txt
```

### Running the App

```bash
streamlit run Poker_Tracker.py
```

The app will open in your default web browser at `http://localhost:8501`

## 📱 App Structure

### 1. Landing Page (`Poker_Tracker.py`)
- Welcome screen with app explanation
- Debt-to-the-bank logic explanation
- Navigation guidance

### 2. Home Page (`pages/1_Home.py`)
- Add new players with initial buy-ins
- View current game status
- Transfer chips between players
- End game and save results
- Reset game option

### 3. Leaderboard Page (`pages/2_Leaderboard.py`)
- All-time net earnings leaderboard
- Game statistics
- Full game history
- Download options for data

## 📊 Data Storage

Game results are stored in `leaderboard.csv` with the following structure:
- `Name`: Player name
- `Net Earning`: Net earning for that game session

## 🎮 How to Play

1. **Start a Game**: Navigate to the Home page
2. **Add Players**: Enter each player's name and their initial buy-in amount
3. **Track Game**: Use the transfer feature to record chip movements during the game
4. **End Game**: Enter final chip counts for each player and save results
5. **View Stats**: Check the Leaderboard page to see all-time statistics

## 📝 Example

**Game Start:**
- Alex buys in ₹100 → Balance: -₹100
- Sam buys in ₹100 → Balance: -₹100

**During Game:**
- Alex gives ₹50 to Sam
  - Alex: -₹100 + ₹50 = -₹50
  - Sam: -₹100 - ₹50 = -₹150

**Game End:**
- Alex has ₹70 in chips → Net: ₹70 + (-₹50) = **₹20 profit**
- Sam has ₹130 in chips → Net: ₹130 + (-₹150) = **-₹20 loss**

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and CSV handling
- **Python**: Core programming language

## 📄 License

This project is open source and available for personal use.

## 🤝 Contributing

Feel free to fork this project and submit pull requests with improvements!

---

**Happy Playing! 🎰♠️♥️♣️♦️**