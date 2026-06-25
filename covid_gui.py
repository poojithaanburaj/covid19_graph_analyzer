import tkinter as tk
root=tk.Tk()
root.title("COVID-19 Graph Analyzer")
root.geometry("600x400")
title=tk.Label(
    root,
    text="COVID-19 Graph Analyzer",
    font=("Arial", 20)
)
title.pack(pady=20)
graph_btn = tk.Button(
    root,
    text="show India COVID Graph",
    font=("Arial", 12)
)
graph_btn.pack(pady=20)
root.mainloop()