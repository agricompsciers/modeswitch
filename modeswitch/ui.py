import tkinter as tk
import chrome

root = tk.Tk()
root.title = "Automatic Launcher"
root.geometry("550x350")
root.configure(bg="lightblue")

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

launch_relax_button = tk.Button(button_frame, text="Launch Relax", command=lambda: chrome.launch_chrome_relax(chrome.modes))
launch_work_button = tk.Button(button_frame, text="Launch Work", command=lambda: chrome.launch_chrome_work(chrome.modes))

launch_relax_button.grid(row=0, column=0, padx=5)
launch_work_button.grid(row=0, column=1, padx=5)

root.mainloop()