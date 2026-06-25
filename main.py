import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt
from tkinter import messagebox 
root=tk.Tk()
root.configure(bg="#E3F2FD")
root.title("COVID-19 graph Analyzer")
root.geometry("700x600")
data = pd.read_csv("owid-covid-data.csv")
countries = sorted(data["location"].dropna().unique())
country_Var = tk.StringVar()
country_Var.set("India")
title_label = tk.Label(
    root,
    text="COVID-19 Graph Analyzer",
    font=("Segoe UI",20,"bold"),
    bg="#E3F2FD",
    fg="#0D47A1"
)
title_label.pack(pady=10)
dropdown = tk.OptionMenu(
    root,
    country_Var,
    *countries
)
dropdown.config(
    bg="#BBDEFB",
    fg="#0D47A1",
    font=("Segoe UI",11)
)
dropdown.pack(pady=10)
result_label = tk.Label(root, text="")
result_label.pack(pady=10)
def show_graph():
    selected_country = country_Var.get()
    country_data = data[data["location"] ==selected_country]
    if country_data.empty:
        result_label.config(text="No data available")
        return
    country_data = country_data.dropna(
        subset=["total_cases","total_deaths"],
        how="all"
    )
    latest = country_data.iloc[-1]
    print(latest["total_cases"])
    print(latest["total_deaths"])
    total_cases = latest["total_cases"]
    if pd.isna(total_cases):
        total_cases =0
        
    total_deaths= latest["total_deaths"]
    if pd.isna(total_deaths):
        total_deaths = 0
    result_label.config(
        text=f"Total Cases:{total_cases:,.0f}\nTotal Deaths:{total_deaths:,.0f}"
    )
    plt.figure(figsize=(10,6))
    country_data = country_data.iloc[::30]
    plt.plot(country_data["date"],
            country_data["total_cases"])
    plt.title(f"COVID-19 Total Cases in {selected_country}")
    plt.xlabel("Date")
    plt.ylabel("Total Cases")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
def show_deaths_graph():
    selected_country = country_Var.get()
    country_data = data[data["location"] == selected_country]
    plt.figure(figsize=(12,6))
    country_data = country_data.iloc[::30]
    plt.plot(
        country_data["date"],
        country_data["total_deaths"],
        color="red"
    )
    plt.title(f"COVID-19 Total Deaths in {selected_country}")
    plt.xlabel("date")
    plt.ylabel("Total Deaths")
    plt.grid(True)
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
def show_vaccination_graph():
    selected_country = country_Var.get()
    country_data = data[data["location"] == selected_country]
    plt.figure(figsize=(12,6))
    country_data = country_data.iloc[::30]
    plt.plot(
        country_data["date"],
        country_data["total_vaccinations"],
        color="green"
    )
    plt.title(f"COVID-19 Vaccinations in {selected_country}")
    plt.xlabel("date")
    plt.ylabel("Total Vaccinations")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
def show_statstics():
    selected_country = country_Var.get()
    country_data = data[data["location"] == selected_country]
    latest_data = country_data.dropna(
        subset=["total_cases", "total_deaths","total_vaccinations"]
    ).iloc[-1]
    result =(
        f"Total Cases:{latest_data['total_cases']}\n\n"
        f"Total Deaths:{latest_data['total_deaths']}\n"
        f"Total Vaccinations:{latest_data['total_vaccinations']}"
    )
    messagebox.showinfo("COVID-19 Statistics",result)
def export_report():
    selected_country = country_Var.get()
    country_data = data[data["location"] == selected_country]
    latest_data = country_data.iloc[-1]
    report=pd.DataFrame({
        "Country":[selected_country],
        "Total Cases":[latest_data["total_cases"]],
        "Total Vaccinations":[latest_data["total_vaccinations"]]    
    })
    report.to_csv("covid_report.csv",index=False)
    messagebox.showinfo(
        "Success",
        "Report saved as covid_report.csv"
    )
def show_top10_countries():
    country_only = data[data["continent"].notna()]
    top10 = country_only.groupby("location",as_index=False)["total_cases"].max()
    top10 = top10.sort_values("total_cases",ascending=False)
    top10=(top10.head(10))
    plt.figure(figsize=(10,6))
    plt.bar(top10["location"],top10["total_cases"])
    plt.title("Top 10 Countries by Total COVID-19 Cases")
    plt.xlabel("Country")
    plt.ylabel("Total Cases")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()   
graph_button = tk.Button(
    root,
    text="Show Graph",
    command=show_graph,
    bg="#4CAF50",
    fg="white",
    font=("Segoe UI", 10,"bold")
)
graph_button.pack(pady=10)
death_button = tk.Button(
    root,
    text="show Deaths Graph",
    command=show_deaths_graph,
    bg="#F44336",
    fg="white",
    font=("Segoe UI", 10,"bold")
)
death_button.pack(pady=10)
vacc_button = tk.Button(
    root,
    text="Show Vaccination Graph",
    command=show_vaccination_graph,
    bg="#2196E3",
    fg="white",
    font=("Segoe UI", 10, "bold")
)
vacc_button.pack(pady=10)
stats_button =  tk.Button(
    root,
    text="Show Statistics",
    command=show_statstics,
    bg="#FF9800",
    fg="white",
    font=("Segoe UI", 10, "bold")
)
stats_button.pack(pady=10)
export_button =tk.Button(
    root,
    text="Export Report",
    command=export_report,
    bg="#9C27B0",
    fg="white",
    font=("Segoe UI", 10 ,"bold")
)    
export_button.pack(pady=10)
top10_button = tk.Button(
    root,
    text="Top 10 Countries",
    command=show_top10_countries,
    bg="#009688",
    fg="white",
    font=("Segoe UI", 10,"bold")
)
top10_button.pack(pady=10)
root.mainloop()
    
    