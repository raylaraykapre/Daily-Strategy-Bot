"""
Daily Levels Trading Bot - Professional GUI Application
Fast, responsive interface with immediate stop capability
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import queue
import json
import logging
import os
import sys
import time
from datetime import datetime

import bot_mobile_lite
from bybit_client_lite import BybitClientLite

# Queue for thread-safe GUI updates
message_queue = queue.Queue()
bot_thread = None
bot_instance = None
stop_event = threading.Event()

# Configure logging to queue
class QueueHandler(logging.Handler):
    def __init__(self, log_queue):
        super().__init__()
        self.log_queue = log_queue

    def emit(self, record):
        try:
            self.log_queue.put(self.format(record))
        except:
            pass

# Get Bybit pairs dynamically
COMMON_BYBIT_PAIRS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "ZECUSDT",
    "BNBUSDT", "ADAUSDT", "LINKUSDT", "AVAXUSDT", "MATICUSDT", "UNIUSDT",
    "LTCUSDT", "BCHUSDT", "VETUSDT", "DOTUSDT", "TRXUSDT", "XLMUSDT",
    "ATOMUSDT", "GMXUSDT", "ARBUSDT", "OPUSDT", "APTUSDT", "SUIUSDT",
    "BLURUSDT", "STXUSDT", "ORDIUSDT", "INJUSDT", "HYPEUSDT", "FARTCOINUSDT"
]

TIMEFRAMES = ["1", "5", "15", "60", "240", "1440"]
TIMEFRAME_NAMES = ["1 min", "5 min", "15 min", "1 hour", "4 hour", "1 day"]


class TradingBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily Levels Trading Bot - newbot")
        self.root.geometry("900x750")
        self.root.resizable(True, True)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        self.bot_running = False
        self.config = self.load_config()
        
        # Setup logging
        self.setup_logging()
        
        # Create GUI
        self.create_widgets()
        
        # Start message queue processor
        self.process_queue()
    
    def setup_logging(self):
        """Setup logging to GUI"""
        queue_handler = QueueHandler(message_queue)
        queue_handler.setFormatter(logging.Formatter('%(asctime)s - %(message)s', '%H:%M:%S'))
        logging.getLogger().addHandler(queue_handler)
        logging.getLogger().setLevel(logging.INFO)
    
    def load_config(self):
        """Load configuration"""
        config_file = 'mobile_config.json'
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return self.get_default_config()
    
    def get_default_config(self):
        """Get default config"""
        return {
            "api_key": "",
            "api_secret": "",
            "testnet": True,
            "demo": True,
            "trading_pairs": ["BTCUSDT", "ETHUSDT", "SOLUSDT"],
            "leverage": {pair: 10 for pair in COMMON_BYBIT_PAIRS},
            "position_size_percent": 85,
            "timeframe": "300",
            "stop_loss_percent": 37,
            "enable_stop_loss": True,
            "take_profit_percent": 150,
            "enable_take_profit": True,
            "check_interval": 60
        }
    
    def save_config(self):
        """Save configuration"""
        config_file = 'mobile_config.json'
        try:
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            self.log(f"Error saving config: {e}")
    
    def create_widgets(self):
        """Create GUI widgets"""
        # Top frame - API Keys
        api_frame = ttk.LabelFrame(self.root, text="API Configuration", padding=10)
        api_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(api_frame, text="API Key:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.api_key_var = tk.StringVar(value=self.config.get('api_key', ''))
        ttk.Entry(api_frame, textvariable=self.api_key_var, width=50, show="*").grid(row=0, column=1, padx=5, sticky=tk.EW)
        
        ttk.Label(api_frame, text="API Secret:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.api_secret_var = tk.StringVar(value=self.config.get('api_secret', ''))
        ttk.Entry(api_frame, textvariable=self.api_secret_var, width=50, show="*").grid(row=1, column=1, padx=5, sticky=tk.EW)
        
        api_frame.columnconfigure(1, weight=1)
        
        # Trading Settings Frame
        settings_frame = ttk.LabelFrame(self.root, text="Trading Settings", padding=10)
        settings_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Row 1: Mode selection
        ttk.Label(settings_frame, text="Mode:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.demo_var = tk.BooleanVar(value=self.config.get('demo', True))
        self.testnet_var = tk.BooleanVar(value=self.config.get('testnet', True))
        
        ttk.Checkbutton(settings_frame, text="Demo Mode", variable=self.demo_var).grid(row=0, column=1, sticky=tk.W, padx=5)
        ttk.Checkbutton(settings_frame, text="Testnet", variable=self.testnet_var).grid(row=0, column=2, sticky=tk.W, padx=5)
        
        # Row 2: Timeframe selection
        ttk.Label(settings_frame, text="Timeframe:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.timeframe_var = tk.StringVar(value=self.config.get('timeframe', '300'))
        timeframe_combo = ttk.Combobox(settings_frame, textvariable=self.timeframe_var, 
                                       values=TIMEFRAME_NAMES, state='readonly', width=15)
        timeframe_combo.grid(row=1, column=1, sticky=tk.W, padx=5)
        
        # Row 3: Position Size
        ttk.Label(settings_frame, text="Position Size (% of wallet):").grid(row=2, column=0, sticky=tk.W, padx=5)
        self.position_size_var = tk.IntVar(value=int(self.config.get('position_size_percent', 85)))
        position_spin = ttk.Spinbox(settings_frame, from_=5, to=100, textvariable=self.position_size_var, width=15)
        position_spin.grid(row=2, column=1, sticky=tk.W, padx=5)
        
        # Row 4: Stop Loss and Take Profit
        ttk.Label(settings_frame, text="Stop Loss (% ROI):").grid(row=3, column=0, sticky=tk.W, padx=5)
        self.sl_var = tk.IntVar(value=int(self.config.get('stop_loss_percent', 37)))
        ttk.Spinbox(settings_frame, from_=5, to=100, textvariable=self.sl_var, width=15).grid(row=3, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(settings_frame, text="Take Profit (% ROI):").grid(row=4, column=0, sticky=tk.W, padx=5)
        self.tp_var = tk.IntVar(value=int(self.config.get('take_profit_percent', 150)))
        ttk.Spinbox(settings_frame, from_=10, to=500, textvariable=self.tp_var, width=15).grid(row=4, column=1, sticky=tk.W, padx=5)
        
        settings_frame.columnconfigure(1, weight=1)
        
        # Trading Pairs Frame
        pairs_frame = ttk.LabelFrame(self.root, text="Select Trading Pairs", padding=10)
        pairs_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create scrollable frame for pairs
        canvas = tk.Canvas(pairs_frame, height=120)
        scrollbar = ttk.Scrollbar(pairs_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create checkbuttons for each pair
        self.pair_vars = {}
        selected_pairs = self.config.get('trading_pairs', [])
        
        for i, pair in enumerate(COMMON_BYBIT_PAIRS):
            var = tk.BooleanVar(value=pair in selected_pairs)
            self.pair_vars[pair] = var
            cb = ttk.Checkbutton(scrollable_frame, text=pair, variable=var)
            cb.grid(row=i//6, column=i%6, sticky=tk.W, padx=2, pady=2)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Leverage Frame
        leverage_frame = ttk.LabelFrame(self.root, text="Leverage Settings", padding=10)
        leverage_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(leverage_frame, text="Set leverage for selected pairs:").pack(anchor=tk.W, padx=5)
        
        leverage_control_frame = ttk.Frame(leverage_frame)
        leverage_control_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(leverage_control_frame, text="Leverage:").pack(side=tk.LEFT, padx=5)
        self.leverage_var = tk.IntVar(value=10)
        ttk.Spinbox(leverage_control_frame, from_=1, to=100, textvariable=self.leverage_var, width=10).pack(side=tk.LEFT, padx=5)
        ttk.Button(leverage_control_frame, text="Apply to Selected", command=self.apply_leverage).pack(side=tk.LEFT, padx=5)
        
        # Control Buttons Frame
        control_frame = ttk.Frame(self.root)
        control_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.start_button = ttk.Button(control_frame, text="▶ START BOT", command=self.start_bot)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = ttk.Button(control_frame, text="⏹ STOP BOT", command=self.stop_bot, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(control_frame, text="Save Config", command=self.save_and_update_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Clear Logs", command=self.clear_logs).pack(side=tk.LEFT, padx=5)
        
        # Status Frame
        status_frame = ttk.LabelFrame(self.root, text="Bot Status", padding=5)
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.status_var = tk.StringVar(value="🔴 STOPPED")
        ttk.Label(status_frame, textvariable=self.status_var, font=("Arial", 12, "bold")).pack(anchor=tk.W, padx=5)
        
        # Log Frame
        log_frame = ttk.LabelFrame(self.root, text="Activity Log", padding=5)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, width=100, state=tk.DISABLED)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for colors
        self.log_text.tag_configure("INFO", foreground="black")
        self.log_text.tag_configure("ERROR", foreground="red")
        self.log_text.tag_configure("SUCCESS", foreground="green")
    
    def apply_leverage(self):
        """Apply leverage to selected pairs"""
        lev = self.leverage_var.get()
        for pair, var in self.pair_vars.items():
            if var.get():
                self.config['leverage'][pair] = lev
        self.log(f"✓ Leverage set to {lev}x for selected pairs")
    
    def save_and_update_config(self):
        """Save and update configuration"""
        try:
            self.config['api_key'] = self.api_key_var.get()
            self.config['api_secret'] = self.api_secret_var.get()
            self.config['demo'] = self.demo_var.get()
            self.config['testnet'] = self.testnet_var.get()
            self.config['position_size_percent'] = self.position_size_var.get()
            self.config['stop_loss_percent'] = self.sl_var.get()
            self.config['take_profit_percent'] = self.tp_var.get()
            
            # Get timeframe value from selection
            tf_index = TIMEFRAME_NAMES.index(self.timeframe_var.get())
            self.config['timeframe'] = TIMEFRAMES[tf_index]
            
            # Get selected pairs
            self.config['trading_pairs'] = [pair for pair, var in self.pair_vars.items() if var.get()]
            
            if not self.config['trading_pairs']:
                messagebox.showwarning("Warning", "Please select at least one trading pair")
                return
            
            self.save_config()
            messagebox.showinfo("Success", "Configuration saved successfully!")
            self.log("✓ Configuration saved")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving config: {e}")
            self.log(f"✗ Error: {e}")
    
    def start_bot(self):
        """Start the trading bot"""
        try:
            # Validate API keys
            if not self.api_key_var.get() or not self.api_secret_var.get():
                messagebox.showerror("Error", "Please enter API key and secret")
                return
            
            # Save config before starting
            self.save_and_update_config()
            
            global bot_thread, bot_instance, stop_event
            stop_event.clear()
            
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.status_var.set("🟢 RUNNING")
            
            # Start bot in separate thread
            bot_thread = threading.Thread(target=self.run_bot, daemon=False)
            bot_thread.start()
            
            self.log("✓ Bot started successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Error starting bot: {e}")
            self.log(f"✗ Error: {e}")
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_var.set("🔴 STOPPED")
    
    def run_bot(self):
        """Run the bot (in separate thread)"""
        global bot_instance, stop_event
        try:
            bot_mobile_lite.stop_flag = False
            bot_instance = bot_mobile_lite.LiteMobileBot()
            bot_instance.running = True
            
            # Main bot loop
            last_status = time.time()
            while bot_instance.running and not stop_event.is_set():
                if bot_mobile_lite.stop_flag or stop_event.is_set():
                    break
                
                bot_instance.check_stop_loss_take_profit()
                bot_instance.check_signals()
                
                if time.time() - last_status > 300:
                    bot_instance.status()
                    last_status = time.time()
                
                # Check stop event frequently
                for _ in range(int(bot_instance.config.get('check_interval', 60))):
                    if bot_mobile_lite.stop_flag or stop_event.is_set():
                        break
                    time.sleep(0.1)  # Check every 100ms for stop event
            
            bot_instance.running = False
        except Exception as e:
            self.log(f"✗ Bot error: {e}")
        finally:
            self.stop_bot()
    
    def stop_bot(self):
        """Stop the trading bot immediately"""
        global bot_instance, stop_event, bot_thread
        
        try:
            # Signal immediate stop
            stop_event.set()
            bot_mobile_lite.stop_flag = True
            
            if bot_instance:
                bot_instance.running = False
            
            # Wait for thread to finish (max 2 seconds)
            if bot_thread and bot_thread.is_alive():
                bot_thread.join(timeout=2)
            
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_var.set("🔴 STOPPED")
            self.log("✓ Bot stopped immediately")
        except Exception as e:
            self.log(f"✗ Error stopping bot: {e}")
    
    def log(self, message):
        """Add message to log"""
        message_queue.put(message)
    
    def process_queue(self):
        """Process message queue and update GUI"""
        try:
            while True:
                message = message_queue.get_nowait()
                
                # Add to text widget
                self.log_text.config(state=tk.NORMAL)
                
                # Determine tag based on content
                if "✗" in message or "Error" in message or "error" in message:
                    tag = "ERROR"
                elif "✓" in message or "Success" in message:
                    tag = "SUCCESS"
                else:
                    tag = "INFO"
                
                self.log_text.insert(tk.END, message + "\n", tag)
                self.log_text.see(tk.END)
                self.log_text.config(state=tk.DISABLED)
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.process_queue)
    
    def clear_logs(self):
        """Clear log display"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def on_closing(self):
        """Handle window closing"""
        if self.bot_running:
            if messagebox.askokcancel("Quit", "Bot is running. Stop bot and close?"):
                self.stop_bot()
                self.root.destroy()
        else:
            self.root.destroy()


def main():
    """Main entry point"""
    root = tk.Tk()
    gui = TradingBotGUI(root)
    root.protocol("WM_DELETE_WINDOW", gui.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()
