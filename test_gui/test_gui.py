import tkinter as tk
from tkinter import ttk, messagebox
import random

# --- 1. New Test Logic: System Health Checks ---
# These functions simulate real checks and return a status and a detail message.

def check_cpu():
    """Simulates a CPU usage check."""
    usage = random.randint(30, 95)  # Random usage between 30% and 95%
    if usage < 80:
        return "Pass", f"CPU: {usage}%"
    else:
        return "Fail", f"CPU: {usage}% (High!)"

def check_memory():
    """Simulates a memory (RAM) usage check."""
    usage = random.randint(50, 98)  # Random usage between 50% and 98%
    if usage < 90:
        return "Pass", f"RAM: {usage}%"
    else:
        return "Fail", f"RAM: {usage}% (Full!)"

def check_disk():
    """Simulates a disk space check."""
    free_space = random.randint(5, 70)  # Random free space between 5% and 70%
    if free_space > 10:
        return "Pass", f"Disk: {free_space}% free"
    else:
        return "Fail", f"Disk: {free_space}% (Low!)"


# --- 2. Function to Run Tests and Update GUI ---
def run_tests():
    """
    Runs all health checks and updates the GUI labels.
    """
    # Get results from our test functions
    test_1_result, test_1_detail = check_cpu()
    test_2_result, test_2_detail = check_memory()
    test_3_result, test_3_detail = check_disk()

    # Update the text of the StringVars with the details
    status_1_var.set(test_1_detail)
    status_2_var.set(test_2_detail)
    status_3_var.set(test_3_detail)

    # Update the *style* of the labels based on Pass/Fail
    # This automatically changes the color
    status_1_label.config(style=f"{test_1_result}.TLabel")
    status_2_label.config(style=f"{test_2_result}.TLabel")
    status_3_label.config(style=f"{test_3_result}.TLabel")

    # Show a summary popup
    summary = f"CPU Check: {test_1_result}\nMemory Check: {test_2_result}\nDisk Check: {test_3_result}"
    messagebox.showinfo("Health Check Results", summary)


# --- 3. Create the Main Window ---
root = tk.Tk()
root.title("System Health Monitor")
root.geometry("450x350")
root.configure(bg="#2E2E2E")  # Set a dark background color

# --- 4. Configure Styles for an Attractive Look ---
style = ttk.Style()
style.theme_use('clam')  # Use a modern theme

# Colors
BG_COLOR = "#2E2E2E"
TEXT_COLOR = "#FFFFFF"
PASS_COLOR = "#4CAF50"  # Green
FAIL_COLOR = "#F44336"  # Red
BTN_COLOR = "#4A90E2"  # Blue
BTN_HOVER = "#357ABD"

# Configure main frame
style.configure("TFrame", background=BG_COLOR)

# Configure button
style.configure("TButton", 
                font=("Segoe UI", 12, "bold"), 
                padding=10,
                background=BTN_COLOR, 
                foreground="white")
style.map("TButton", background=[('active', BTN_HOVER)]) # Button color on hover

# Configure labels
style.configure("Header.TLabel", 
                font=("Segoe UI", 16, "bold"), 
                foreground=TEXT_COLOR,
                background=BG_COLOR)
style.configure("Test.TLabel", 
                font=("Segoe UI", 12), 
                foreground=TEXT_COLOR,
                background=BG_COLOR)

# Configure the dynamic status labels
style.configure("Status.TLabel", 
                font=("Segoe UI", 12, "italic"), 
                foreground="#AAAAAA", 
                background=BG_COLOR)
style.configure("Pass.TLabel", 
                font=("Segoe UI", 12, "bold"), 
                foreground=PASS_COLOR, 
                background=BG_COLOR)
style.configure("Fail.TLabel", 
                font=("Segoe UI", 12, "bold"), 
                foreground=FAIL_COLOR, 
                background=BG_COLOR)


# --- 5. Create and Place Widgets ---
main_frame = ttk.Frame(root, padding="20", style="TFrame")
main_frame.pack(fill="both", expand=True)

# Use StringVars to easily update label text
status_1_var = tk.StringVar(value="Not Run")
status_2_var = tk.StringVar(value="Not Run")
status_3_var = tk.StringVar(value="Not Run")

# --- Title ---
title_label = ttk.Label(main_frame, text="System Health Check", style="Header.TLabel", anchor="center")
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

# --- Headers ---
ttk.Label(main_frame, text="Test Case", style="Header.TLabel").grid(row=1, column=0, sticky="w", padx=5, pady=5)
ttk.Label(main_frame, text="Status", style="Header.TLabel").grid(row=1, column=1, sticky="w", padx=5, pady=5)

# --- Test Case 1: CPU ---
ttk.Label(main_frame, text="Test 1: CPU Usage", style="Test.TLabel").grid(row=2, column=0, sticky="w", padx=5, pady=10)
status_1_label = ttk.Label(main_frame, textvariable=status_1_var, style="Status.TLabel")
status_1_label.grid(row=2, column=1, sticky="w", padx=5, pady=10)

# --- Test Case 2: Memory ---
ttk.Label(main_frame, text="Test 2: Memory Usage", style="Test.TLabel").grid(row=3, column=0, sticky="w", padx=5, pady=10)
status_2_label = ttk.Label(main_frame, textvariable=status_2_var, style="Status.TLabel")
status_2_label.grid(row=3, column=1, sticky="w", padx=5, pady=10)

# --- Test Case 3: Disk ---
ttk.Label(main_frame, text="Test 3: Disk Space", style="Test.TLabel").grid(row=4, column=0, sticky="w", padx=5, pady=10)
status_3_label = ttk.Label(main_frame, textvariable=status_3_var, style="Status.TLabel")
status_3_label.grid(row=4, column=1, sticky="w", padx=5, pady=10)

# --- Run Button ---
# We put the button in its own frame to center it
button_frame = ttk.Frame(main_frame, style="TFrame")
button_frame.grid(row=5, column=0, columnspan=2, pady=20)
button_frame.columnconfigure(0, weight=1) # This helps center the button
run_button = ttk.Button(button_frame, text="Run Health Checks", command=run_tests, style="TButton")

# --- THIS IS THE CORRECTED LINE ---
run_button.grid(row=0, column=0) 


# --- 6. Start the Application ---
root.mainloop()