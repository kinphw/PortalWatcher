import tkinter as tk
from tkinter import messagebox
from browser_handler import BrowserHandler

class PortalWatcherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Portal Watcher")
        self.root.geometry("400x450")

        self.browser_handler = BrowserHandler()
        self.is_watching = False
        self.timer_id = None

        self._init_ui()

    def _init_ui(self):
        # 1. Browser Control
        frame_browser = tk.LabelFrame(self.root, text="Browser Control", padx=10, pady=10)
        frame_browser.pack(fill="x", padx=10, pady=5)

        btn_open = tk.Button(frame_browser, text="Open Browser (Login Manually)", command=self.open_browser)
        btn_open.pack(fill="x")

        # 2. Settings
        frame_settings = tk.LabelFrame(self.root, text="Settings", padx=10, pady=10)
        frame_settings.pack(fill="x", padx=10, pady=5)

        # Locator
        tk.Label(frame_settings, text="CSS Selector:").pack(anchor="w")
        self.entry_locator = tk.Entry(frame_settings)
        self.entry_locator.pack(fill="x", pady=(0, 5))
        self.entry_locator.insert(0, "body") # Default

        # Keyword
        tk.Label(frame_settings, text="Target Keyword:").pack(anchor="w")
        self.entry_keyword = tk.Entry(frame_settings)
        self.entry_keyword.pack(fill="x", pady=(0, 5))

        # Scope
        tk.Label(frame_settings, text="Search Scope:").pack(anchor="w")
        self.var_scope = tk.StringVar(value="Self")
        
        frame_scope = tk.Frame(frame_settings)
        frame_scope.pack(anchor="w")
        
        tk.Radiobutton(frame_scope, text="Self (Element Text)", variable=self.var_scope, value="Self").pack(anchor="w")
        tk.Radiobutton(frame_scope, text="Child (Decendants)", variable=self.var_scope, value="Child").pack(anchor="w")
        tk.Radiobutton(frame_scope, text="Sibling (Next Sibling)", variable=self.var_scope, value="Sibling").pack(anchor="w")

        # Interval
        tk.Label(frame_settings, text="Refresh Interval (seconds):").pack(anchor="w", pady=(5, 0))
        self.scale_interval = tk.Scale(frame_settings, from_=1, to=60, orient="horizontal")
        self.scale_interval.set(30) # Default
        self.scale_interval.pack(fill="x")

        # 3. Actions
        frame_actions = tk.Frame(self.root, padx=10, pady=10)
        frame_actions.pack(fill="x", padx=10, pady=5)

        self.btn_watch = tk.Button(frame_actions, text="Watch (Start)", command=self.start_watch, bg="#ddffdd")
        self.btn_watch.pack(side="left", expand=True, fill="x", padx=5)

        self.btn_stop = tk.Button(frame_actions, text="Stop", command=self.stop_watch, bg="#ffdddd", state="disabled")
        self.btn_stop.pack(side="right", expand=True, fill="x", padx=5)

        # 4. Status
        self.lbl_status = tk.Label(self.root, text="Status: Ready", bd=1, relief="sunken", anchor="w")
        self.lbl_status.pack(side="bottom", fill="x")

    def open_browser(self):
        try:
            self.lbl_status.config(text="Status: Opening Browser...")
            self.root.update()
            self.browser_handler.start_browser()
            self.lbl_status.config(text="Status: Browser Opened. Please Login.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open browser:\n{e}")
            self.lbl_status.config(text="Status: Error")

    def start_watch(self):
        selector = self.entry_locator.get()
        keyword = self.entry_keyword.get()

        if not selector or not keyword:
            messagebox.showwarning("Warning", "Please enter both CSS Selector and Keyword.")
            return

        if not self.browser_handler.page:
            messagebox.showwarning("Warning", "Please open the browser first.")
            return

        self.is_watching = True
        self.btn_watch.config(state="disabled")
        self.btn_stop.config(state="normal")
        self.entry_locator.config(state="disabled")
        self.entry_keyword.config(state="disabled")
        
        self.lbl_status.config(text="Status: Monitoring started...")
        self.monitor_loop()

    def stop_watch(self):
        self.is_watching = False
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        
        self.btn_watch.config(state="normal")
        self.btn_stop.config(state="disabled")
        self.entry_locator.config(state="normal")
        self.entry_keyword.config(state="normal")
        self.lbl_status.config(text="Status: Monitoring stopped.")

    def monitor_loop(self):
        if not self.is_watching:
            return

        selector = self.entry_locator.get()
        keyword = self.entry_keyword.get()
        scope = self.var_scope.get()

        self.lbl_status.config(text="Status: Checking...")
        # Note: This might freeze UI slightly during reload
        found, msg = self.browser_handler.check_content(selector, keyword, scope)

        if found:
            self.lbl_status.config(text="Status: KEYWORD FOUND!")
            # Bring window to front or similar?
            # self.root.lift() 
            # self.root.attributes('-topmost',True)
            # self.root.after_idle(self.root.attributes,'-topmost',False)
            
            messagebox.showinfo("ALERT", f"Keyword '{keyword}' found in '{selector}'!")
            
            # Stop watching after find? Or continue? 
            # Requirement 1: "MsgBox로 사용자에게 알려주는 기능"
            # Usually users want it invalidates the current state or they will check it.
            # I will stop watching to avoid spamming MsgBox if they don't close it fast enough.
            self.stop_watch()
            return
        else:
            self.lbl_status.config(text=f"Status: Scanned. Not found. Last check: {msg}")

        # Schedule next check based on slider
        interval_ms = self.scale_interval.get() * 1000
        self.timer_id = self.root.after(interval_ms, self.monitor_loop)

    def on_close(self):
        self.stop_watch()
        self.browser_handler.close()
        self.root.destroy()
